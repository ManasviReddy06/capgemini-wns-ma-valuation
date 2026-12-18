"""Offline checks for tracked paths, credential patterns, packages and local Markdown targets."""
import re
import subprocess
import sys
from io import BytesIO
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

ROOT = Path.cwd()
BLOCK = re.compile(r"(^|/)(?:\.env(?:\..*)?|\.venv[^/]*|node_modules|__pycache__|qa|secrets\.toml|credentials[^/]*\.json)(/|$)|\.(?:pem|key|pfx|parquet|zip|pyc|log|inspect\.ndjson)$|^data/raw/(?!README\.md$)|^reports/stress/npv\.csv$|^outputs/risk/risk\.html$", re.I)
SECRETS = {
    "private key": rb"-----BEGIN (?:OPENSSH |RSA |EC |ENCRYPTED )?PRIVATE KEY-----",
    "cloud access ID": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "token": rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[a-zA-Z0-9_]{40,}|sk-(?:proj-)?[a-zA-Z0-9_-]{30,}|AIza[\w-]{35}|xox[baprs]-[\w-]{18,})",
    "credential URL": rb"https?://[^\s/:<>]{1,90}:[^\s/@<>]{4,}@",
    "literal credential": rb"""(?i)\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|password)\s*[:=]\s*["'][\w/+.-]{12,}["']""",
    "personal directory": rb"(?i)(?:[A-Z]:[\\/]+Users[\\/]+(?!Public)|/home/|/Users/)[\w.-]+[\\/]",
    "personal email": rb"(?i)[\w.+-]+@(?:gmail|outlook|hotmail|yahoo)\.com\b",
}


def scan(name, data, issues):
    for label, pattern in SECRETS.items():
        if re.search(pattern, data):
            issues.append(f"{name} - potential {label}")


def main():
    files = set(subprocess.check_output(["git", "ls-files", "-z"]).decode().strip("\0").split("\0"))
    problems = []
    total = links = 0
    for name in sorted(files):
        path = Path(name)
        if BLOCK.search(name) or path.is_symlink():
            problems.append(f"Disallowed path {name}")
            continue
        content = path.read_bytes()
        total += len(content)
        scan(name, content, problems)
        if path.suffix in {".docx", ".xlsx", ".pptx"}:
            with ZipFile(BytesIO(content)) as book:
                for member in book.namelist():
                    if member.endswith((".xml", ".rels")):
                        scan(name + "/" + member, book.read(member), problems)
        if path.suffix == ".md" and not name.startswith("audit/baseline/"):
            for url in re.findall(r"\]\(([^)]+)\)", content.decode()):
                if url.startswith(("#", "https:", "http:", "mailto:")):
                    continue
                links += 1
                try:
                    dest = (path.parent / unquote(url.split("#")[0])).resolve().relative_to(ROOT).as_posix()
                except ValueError:
                    dest = "outside repository"
                if dest not in files and not any(f.startswith(dest.rstrip("/") + "/") for f in files):
                    problems.append(f"{name} - missing {dest}")
    print(f"{len(files)} tracked files, {total:,} bytes, {links} local links")
    if total > 150_000_000:
        problems.append("Tracked files exceed 150 MB")
    for problem in problems:
        print(problem)
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
