#!/usr/bin/env python3
"""Offline validation of manifest structure and pinned PDF bytes."""
import hashlib
import json
from datetime import date
from pathlib import Path
from download_references import ROOT, MANIFEST, approved, target, MAX

def main():
    data=json.loads(MANIFEST.read_text(encoding="utf-8"))
    date.fromisoformat(data["status_reviewed_on"])
    seen=set()
    for item in data["sources"]:
        assert {"id","title","language","kind","issued","url","file","status","sha256","bytes","retrieved_on"} <= item.keys(), item.get("id")
        assert item["id"] not in seen
        seen.add(item["id"])
        assert approved(item["url"])
        assert item["language"] in {"en","si","ta"}
        date.fromisoformat(item["retrieved_on"])
        p=target(item); content=p.read_bytes()
        assert 0<len(content)<=MAX and len(content)==item["bytes"]
        assert content.startswith(b"%PDF-") and b"%%EOF" in content[-2048:]
        assert hashlib.sha256(content).hexdigest()==item["sha256"]
    print(f"Validated {len(seen)} official PDF copies and pinned hashes.")
if __name__=="__main__":
    main()
