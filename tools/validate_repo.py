#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""仓库规则校验（不依赖第三方库）。

用法:
    python tools/validate_repo.py
    python tools/validate_repo.py --root .
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VERSIONS = ["50", "55", "60", "70", "75", "80", "85", "86", "90", "95", "100", "105", "110"]

REQUIRED_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "CONTRIBUTORS.md",
    "VERSIONS.md",
    "ROADMAP.md",
    "docs/README.md",
    "versions/README.md",
    "patches/README.md",
    "tools/README.md",
    "versions/_TEMPLATE/README.md",
    "versions/_TEMPLATE/TUTORIAL.md",
    "versions/_TEMPLATE/BUGS.md",
    "versions/_TEMPLATE/CHANGELOG.md",
    "versions/_TEMPLATE/manifest.json",
    "patches/_TEMPLATE/README.md",
    "patches/_TEMPLATE/manifest.json",
]

FORBIDDEN_SUFFIXES = {
    ".pvf", ".exe", ".dll", ".so", ".lib", ".pdb",
    ".zip", ".rar", ".7z", ".tar", ".tgz", ".gz",
    ".bin", ".img", ".pak",
    ".mp3", ".ogg", ".wav", ".mp4", ".avi", ".wmv",
    ".pem", ".key", ".pfx", ".p12", ".jks",
}

MAX_FILE_BYTES = 5 * 1024 * 1024
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
TOKEN_RE = re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")
PRIVATE_KEY_RE = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")

VERSION_MANIFEST_KEYS = [
    "version", "codename", "status", "branch", "maintainers",
    "baseline", "release", "bug_ledger", "tutorial",
]
VERSION_STATUSES = {"planning", "ongoing", "runnable", "released", "paused"}
PATCH_MANIFEST_KEYS = [
    "id", "version", "title", "author", "date",
    "applies_to", "files", "risk", "test_status",
]


def add(errors, message):
    errors.append(message)


def check_manifest(rel, data, errors):
    if rel.startswith("versions/"):
        for key in VERSION_MANIFEST_KEYS:
            if key not in data:
                add(errors, f"版本 manifest 缺少字段 {key}: {rel}")
        status = data.get("status")
        if status not in VERSION_STATUSES:
            add(errors, f"版本 manifest status 无效({status!r}): {rel}")
    elif rel.startswith("patches/"):
        for key in PATCH_MANIFEST_KEYS:
            if key not in data:
                add(errors, f"修复单 manifest 缺少字段 {key}: {rel}")


def main():
    parser = argparse.ArgumentParser(description="校验仓库规则")
    parser.add_argument("--root", default=".", help="仓库根目录（默认当前目录）")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    errors = []
    file_count = 0

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            add(errors, f"缺少必需文件: {rel}")

    for v in VERSIONS:
        rel = f"versions/v{v}/README.md"
        if not (root / rel).is_file():
            add(errors, f"缺少版本入口: {rel}")

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in parts):
            continue
        file_count += 1
        rel = path.relative_to(root).as_posix()
        suffix = path.suffix.lower()

        if suffix in FORBIDDEN_SUFFIXES:
            add(errors, f"禁止入库的文件类型 {suffix}: {rel}")

        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            add(errors, f"文件超过 5MB（请走 Release/网盘）: {rel} ({size} bytes)")

        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            text = None

        if suffix == ".json":
            try:
                data = json.loads(text if text is not None else raw.decode("utf-8-sig"))
            except Exception as exc:
                add(errors, f"JSON 无法解析: {rel}: {exc}")
            else:
                if path.name == "manifest.json" and isinstance(data, dict):
                    check_manifest(rel, data, errors)

        if text is not None and len(raw) <= 1024 * 1024:
            if TOKEN_RE.search(text):
                add(errors, f"疑似 GitHub Token: {rel}")
            if PRIVATE_KEY_RE.search(text):
                add(errors, f"疑似私钥: {rel}")

        if path.name == ".env" or path.name.startswith(".env."):
            add(errors, f"疑似环境密钥文件: {rel}")

    if errors:
        print(f"校验失败：{len(errors)} 项（检查了 {file_count} 个文件、{len(VERSIONS)} 个版本）")
        for message in errors:
            print(f"  - {message}")
        return 1

    print(f"校验通过：检查了 {file_count} 个文件、{len(VERSIONS)} 个版本。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
