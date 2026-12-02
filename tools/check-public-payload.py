"""Check release payloads for common privacy leaks before publishing.

Pass a portable ZIP, extension ZIP, or extracted installer directory. The
caller still reviews source, dependencies and the exact release asset hashes.
"""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import stat
from zipfile import ZipFile, BadZipFile

PROFILE_PATH = rb"(?i)[a-z]:[\\/]+(?:users|documents and settings)[\\/]+[^\\/\x00\r\n]{1,80}[\\/]"
PROFILE_PATH_UTF16 = re.compile(
    rb"(?i)[a-z]\x00:\x00(?:[\\/]\x00)+(?:u\x00s\x00e\x00r\x00s\x00)(?:[\\/]\x00)+(?:[^\x00\\/\r\n]\x00){1,80}[\\/]\x00"
)
CREDENTIAL = rb"gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_[a-zA-Z0-9_]{40,}|-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----\r?\n[A-Za-z0-9+/]{16,}"
KNOWN_PRIVATE_PROVIDERS = rb"(?i)musicfree|fanqienovel|z-library|\bsabr\b|alipan|quark"
RULES = {
    "embedded_user_path": re.compile(PROFILE_PATH),
    "embedded_user_path_utf16": PROFILE_PATH_UTF16,
    "credential_pattern": re.compile(CREDENTIAL),
    "private_provider_marker": re.compile(KNOWN_PRIVATE_PROVIDERS),
}
RUNTIME_NAMES = {"data", "profile", "profiles", "browser-profile", "logs", "cookies", "login data", "local storage"}
RUNTIME_SUFFIXES = {".db", ".sqlite", ".sqlite3", ".log", ".pfx", ".key"}
CHECK_CONTENT = {".exe", ".dll", ".pyd", ".js", ".mjs", ".json", ".html", ".css", ".ps1", ".txt", ".md", ".py", ".toml"}


def check_entry(name, content):
    path = PurePosixPath(name.replace("\\", "/"))
    parts = {part.casefold() for part in path.parts}
    if not path.parts or path.is_absolute() or ".." in parts or ":" in name:
        return {"unsafe_relative_path"}
    if parts & RUNTIME_NAMES or path.suffix.lower() in RUNTIME_SUFFIXES:
        return {"runtime_or_private_file"}
    if path.suffix.lower() not in CHECK_CONTENT:
        return set()
    return {rule for rule, matcher in RULES.items() if matcher.search(content())}


def scan(path):
    findings = {}
    files = 0

    def record(name, content):
        nonlocal files
        files += 1
        for rule in check_entry(name, content):
            findings[rule] = findings.get(rule, 0) + 1

    if path.is_dir():
        for entry in path.rglob("*"):
            if entry.is_symlink() or getattr(entry.lstat(), "st_file_attributes", 0) & 0x400:
                findings["reparse_point"] = findings.get("reparse_point", 0) + 1
            elif entry.is_file():
                record(entry.relative_to(path).as_posix(), entry.read_bytes)
    else:
        with ZipFile(path) as archive:
            seen = set()
            for item in archive.infolist():
                normalized = item.filename.replace("\\", "/").casefold().rstrip("/")
                if normalized in seen or stat.S_ISLNK(item.external_attr >> 16):
                    findings["duplicate_or_link"] = findings.get("duplicate_or_link", 0) + 1
                seen.add(normalized)
                if not item.is_dir():
                    record(item.filename, lambda: archive.read(item))
    if not files:
        findings["empty_payload"] = 1
    return files, findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payload", type=Path)
    args = parser.parse_args()
    try:
        files, findings = scan(args.payload)
    except (BadZipFile, OSError, RuntimeError):
        parser.exit(2, "Payload could not be read as a ZIP or extracted directory.\n")
    print(json.dumps({"files": files, "findings": findings, "passed": not findings}, sort_keys=True))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
