#!/usr/bin/env python3
"""Download only manifest-listed official PDFs; never overwrite checked copies with mismatched bytes."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen, HTTPRedirectHandler, build_opener

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "references/sources.json"
MAX = 25 * 1024 * 1024
HOSTS = {"dpa.gov.lk", "www.dpa.gov.lk", "documents.gov.lk", "www.documents.gov.lk"}

def approved(url):
    u = urlparse(url)
    return u.scheme == "https" and u.hostname in HOSTS and not u.username and not u.password

class RestrictedRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not approved(newurl):
            raise ValueError("Redirect outside approved official hosts")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def target(entry):
    rel = Path(entry["file"])
    base = (ROOT / "references/official").resolve()
    path = (ROOT / rel).resolve()
    if rel.is_absolute() or path.parent != base or path.suffix != ".pdf":
        raise ValueError("Invalid PDF path")
    return path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-hashes", action="store_true", help="Record hashes for previously unpinned official PDFs; never replace an existing hash.")
    parser.add_argument("--retrieved-on", help="ISO date for newly recorded copies (required with --record-hashes)")
    args = parser.parse_args()
    if args.record_hashes:
        from datetime import date
        if not args.retrieved_on:
            parser.error("--retrieved-on is required with --record-hashes")
        date.fromisoformat(args.retrieved_on)
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    opener = build_opener(RestrictedRedirect())
    failures = []
    for entry in data["sources"]:
        try:
            if not approved(entry["url"]):
                raise ValueError("URL not an official HTTPS host")
            path = target(entry)
            expected = entry.get("sha256")
            if path.is_file():
                content = path.read_bytes()
            else:
                with opener.open(Request(entry["url"], headers={"User-Agent":"PrivacyGuard-LK/1.0"}), timeout=35) as response:
                    if not approved(response.geturl()):
                        raise ValueError("Unexpected final host")
                    content = response.read(MAX + 1)
            if len(content) > MAX or not content.startswith(b"%PDF-") or b"%%EOF" not in content[-2048:]:
                raise ValueError("Not a complete PDF or exceeds size limit")
            digest = hashlib.sha256(content).hexdigest()
            if expected and digest != expected:
                raise ValueError("SHA-256 differs from pinned source; review manually")
            if not expected and not args.record_hashes:
                raise ValueError("Unpinned SHA-256; maintainers must review and record")
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                path.write_bytes(content)
            if not expected:
                entry.update(sha256=digest, bytes=len(content), retrieved_on=args.retrieved_on)
            print(f"Verified: {entry['id']}")
        except (OSError, ValueError, KeyError) as exc:
            failures.append(entry.get("id","unknown"))
            print(f"Failed: {entry.get('id','unknown')} ({type(exc).__name__})")
    if args.record_hashes:
        MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    return 1 if failures else 0
if __name__ == "__main__":
    raise SystemExit(main())
