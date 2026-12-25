#!/usr/bin/env python3
"""Local, read-only heuristic privacy scanner. Does not emit matched values or use a network."""
import argparse
import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path
import re
import sys

SKIP = {".git", "node_modules", "vendor", ".venv", "venv", "dist", "build", ".next", "coverage", "__pycache__", ".cache"}
TEXT = {".py", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".html", ".vue", ".svelte", ".sql", ".php", ".java", ".kt", ".swift", ".json", ".yaml", ".yml", ".toml", ".ini", ".conf", ".env"}
DATA = {".csv", ".xlsx", ".xls", ".sqlite", ".db", ".sql.gz", ".dump"}
MAX_FILE = 750_000
MAX_FILES = 10_000
MAX_FINDINGS = 500
SEVERITY_ORDER = {"high":0,"medium":1,"low":2,"informational":3}
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
IDENTIFIER = re.compile(r"(?<!\d)(?:\d{12}|\d{9}[vVxX])(?!\d)")
CONTROL = re.compile(r"[\x00-\x1f\x7f]")

@dataclass(frozen=True)
class Finding:
    rule: str
    severity: str
    path: str
    line: int | None
    message: str
    reference: str
    evidence: str = "heuristic; manual confirmation required"

RULES = [
    ("SECRET_LITERAL", "high", re.compile(r"(?i)\b(?:api[_-]?key|secret[_-]?key|private[_-]?key|access[_-]?token|password|service[_-]?role[_-]?key|discord[_-]?token)\b\s*[:=]\s*['\"][^'\"]{12,}['\"]"), "Possible hardcoded credential. Inspect locally; never paste its value into a report. Rotate if verified exposed.", "s10; engineering security"),
    ("PRIVATE_KEY", "high", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Possible embedded private key; confirm and secure it.", "s10; engineering security"),
    ("BROWSER_SECRET", "high", re.compile(r"(?i)(?:NEXT_PUBLIC_|VITE_|PUBLIC_)[A-Z_]*(?:SERVICE_ROLE|PRIVATE_KEY|SECRET_KEY)"), "Potential server secret named as a public client variable. Verify build output and rotate if exposed.", "s10; engineering security"),
    ("LOCAL_SENSITIVE_STORAGE", "medium", re.compile(r"(?i)(?:localStorage|sessionStorage)\s*\.\s*setItem\s*\(.*(?:token|password|auth|profile|user|health|cycle|payment|ticket|transaction|patient|student|nic|passport|message)"), "Potentially sensitive browser storage; verify minimization, XSS exposure and deletion.", "ss7,9,10"),
    ("LOG_SENSITIVE", "medium", re.compile(r"(?i)(?:console\.(?:log|debug|info)|logger\.(?:info|debug)|print)\s*\(.*(?:password|token|authorization|personalData|req\.body|request\.body|patient|student|email|nic|passport)"), "Possible personal data or credential logging; review redaction and retention.", "ss7,9,10"),
    ("PUBLIC_STORAGE", "high", re.compile(r"(?i)\b(?:public\s*[:=]\s*true|is_public\s*[:=]\s*true|public-read)\b"), "Possible public storage/access setting; verify the intended object classification.", "s10"),
    ("RLS_DISABLED", "high", re.compile(r"(?i)\bDISABLE\s+ROW\s+LEVEL\s+SECURITY\b"), "Row-level security disabled in SQL; verify the effective data access model.", "s10; engineering security"),
    ("BROAD_POLICY", "medium", re.compile(r"(?i)\b(?:USING|WITH\s+CHECK)\s*\(\s*true\s*\)"), "Broad SQL policy; verify table sensitivity, role scope and effective access.", "s10; engineering security"),
    ("EXTERNAL_AI", "informational", re.compile(r"(?i)\b(?:api\.openai\.com|generativelanguage\.googleapis\.com|new\s+OpenAI\s*\(|new\s+GoogleGenerativeAI\s*\(|generateContent\s*\(|chat\.completions\.create\s*\()"), "Possible external AI processing. Inspect data minimization, vendor terms and actual transfer.", "ss5,7,11,21–22,26"),
    ("SENSITIVE_IDENTIFIER", "medium", re.compile(r"(?i)\b(?:nic|passport|national_id|nationalId)\b\s*[:=]\s*['\"]\d{6,}[vVxX]?['\"]"), "Possible identity-number literal. Verify synthetic fixture status; do not copy the value.", "ss7,10"),
]

def safe_path(path):
    # Avoid releasing identifiers in paths; arbitrary names can still be sensitive.
    result = CONTROL.sub("?", str(path))
    result = EMAIL.sub("[redacted-email]", result)
    result = IDENTIFIER.sub("[redacted-id]", result)
    return result[:350]

def markdown_safe(value):
    # Plain-path rendering; do not allow paths to inject markup.
    return re.sub(r"([\\`*_|\[\]<>])", r"\\\1", str(value)).replace("\n"," ")

def walk(root, max_files):
    """Never follow symlinks. Skip generated and dependency trees."""
    count = 0
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (Path(base)/d).is_symlink())
        for name in sorted(files):
            p = Path(base) / name
            if p.is_symlink() or not p.is_file():
                continue
            if count >= max_files:
                return
            count += 1
            yield p

def scan(root, max_files=MAX_FILES, max_findings=MAX_FINDINGS):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("Project path must be a directory")
    findings = []
    signals = {"privacy_notice_candidate":False,"deletion_candidate":False,"rls_candidate":False,"retention_candidate":False}
    visited = examined = skipped_large = unreadable = 0
    for path in walk(root,max_files):
        visited += 1
        rel = safe_path(path.relative_to(root).as_posix())
        lower = path.name.lower()
        rel_lower = path.relative_to(root).as_posix().lower()
        if re.search(r"privacy|data.protection", rel_lower):
            signals["privacy_notice_candidate"] = True
        if re.search(r"delete.account|account.delete|erasure|delete.user", rel_lower):
            signals["deletion_candidate"] = True
        if re.search(r"retention|cleanup|purge", rel_lower):
            signals["retention_candidate"] = True
        if path.suffix.lower() in DATA or lower.endswith(".sql.gz"):
            findings.append(Finding("DATA_ARTIFACT","medium",rel,None,"Data-like artifact present; review whether it contains real personal data and whether it belongs in source control. Contents were not opened.","ss7,9,10"))
        if lower == ".env" or (lower.startswith(".env.") and lower not in {".env.example",".env.sample",".env.template"}):
            findings.append(Finding("ENV_FILE","medium",rel,None,"Environment file present. Verify it is excluded from version control and public build artifacts; contents were not opened.","s10"))
            if len(findings)>=max_findings: break
            continue
        if path.suffix.lower() not in TEXT:
            if len(findings)>=max_findings: break
            continue
        try:
            if path.stat().st_size>MAX_FILE:
                skipped_large += 1
                continue
            # Check again to avoid following an observed symlink.
            if path.is_symlink():
                continue
            with path.open("rb") as f:
                raw=f.read(MAX_FILE+1)
            if len(raw)>MAX_FILE or b"\x00" in raw:
                skipped_large += 1
                continue
            content = raw.decode("utf-8")
        except (OSError, UnicodeDecodeError):
            unreadable += 1
            continue
        examined+=1
        for number,line in enumerate(content.splitlines(),1):
            if re.search(r"(?i)ENABLE\s+ROW\s+LEVEL\s+SECURITY",line):
                signals["rls_candidate"]=True
            for rule,severity,pattern,message,reference in RULES:
                if pattern.search(line):
                    findings.append(Finding(rule,severity,rel,number,message,reference))
                    if len(findings)>=max_findings: break
            if len(findings)>=max_findings: break
        if len(findings)>=max_findings: break
    findings.sort(key=lambda f:(SEVERITY_ORDER[f.severity],f.path,f.line or 0,f.rule))
    return {
        "tool":"PrivacyGuard LK",
        "assessment":"preliminary heuristic scan, not legal certification",
        "scope":{"visited":visited,"text_examined":examined,"skipped_large_or_binary":skipped_large,"unreadable":unreadable,"limits":{"max_files":max_files,"max_findings":max_findings},"limit_reached":visited>=max_files or len(findings)>=max_findings},
        "candidate_signals":signals,
        "findings":[asdict(f) for f in findings],
        "limitations":["No production or network inspection; no history scanning; no raw values shown.","File and line heuristics are not vulnerability or compliance proof. Missing candidate signals may mean the feature is implemented elsewhere.","Review scope, effective permissions, vendors, policy, deployment and actual data flows manually. Paths are partially redacted but reports should remain private."],
    }

def to_markdown(result):
    out=["# PrivacyGuard LK — preliminary repository scan","",result["assessment"],"",
         f"Files visited: {result['scope']['visited']}; text examined: {result['scope']['text_examined']}; findings: {len(result['findings'])}.",
         "", "## Findings", ""]
    if not result["findings"]: out.append("No heuristic matches. This does not establish compliance.")
    for f in result["findings"]:
        location=markdown_safe(f["path"])+(f":{f['line']}" if f["line"] else "")
        out.extend([f"### {f['severity'].upper()} — {f['rule']}",f"- Location: {location}",f"- Assessment: {f['message']}",f"- Reference to verify: {f['reference']}",""])
    out+=["## Candidate signals",""]
    for k,v in result["candidate_signals"].items():
        out.append(f"- {k}: {'detected (not verified)' if v else 'not detected (unknown)'}")
    out += ["","## Limitations",""]+["- "+x for x in result["limitations"]]
    if result["scope"]["limit_reached"]: out.append("- Scan limit reached; coverage is incomplete.")
    return "\n".join(out)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("--format",choices=["json","markdown"],default="markdown")
    p.add_argument("--max-files",type=int,default=MAX_FILES)
    p.add_argument("--max-findings",type=int,default=MAX_FINDINGS)
    args=p.parse_args()
    if not (1<=args.max_files<=MAX_FILES and 1<=args.max_findings<=MAX_FINDINGS):
        p.error("limits must be positive and within the documented maxima")
    try:
        result=scan(args.project,args.max_files,args.max_findings)
    except (OSError,ValueError):
        p.error("Could not scan the requested directory")
    print(json.dumps(result,ensure_ascii=False,indent=2) if args.format=="json" else to_markdown(result),end="\n")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
