#!/usr/bin/env python3
"""Locate, read or conditionally replace one project's Markdown study notes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def git(root, *args):
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "rev-parse", *args],
            capture_output=True, text=True, timeout=5,
        )
        return proc.stdout.strip() if proc.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def digest(data):
    return hashlib.sha256(data).hexdigest()[:16]


def notebook_paths(root, base):
    """The first path is writable. Other paths are read-only legacy sources."""
    slug = re.sub(r"[^\w.-]+", "-", root.name).strip("-.")[:48] or "project"
    key = digest(os.fsencode(os.path.normcase(str(root))))
    repo = Path(git(root, "--show-toplevel") or root).resolve()
    bases = [base] if base else [Path.home() / ".source-code-tutor"]
    if not base:
        if os.environ.get("CODEX_HOME"):
            bases.append(Path(os.environ["CODEX_HOME"]) / "source-code-tutor")
        bases.append(Path.home() / ".codex" / "source-code-tutor")

    paths = []
    for directory in bases:
        folder = directory.expanduser().resolve() / f"{slug}-{key}"
        if folder in (root, repo) or repo in folder.parents or root in folder.parents:
            if paths:
                continue  # Never import notes from inside the project.
            raise ValueError("请选择项目外的独立笔记目录")
        path = folder / "progress.md"
        if path not in paths:
            paths.append(path)
    return paths


def read_note(paths):
    for path in paths:
        if path.parent.is_symlink() or path.is_symlink():
            raise ValueError("拒绝读写指向其他位置的进度链接")
        try:
            data = path.read_bytes()
        except FileNotFoundError:
            continue
        return digest(data), data.decode("utf-8"), path
    return "new", "", None


def save_note(paths, expected, data):
    if not data.strip():
        raise ValueError("拒绝保存空白进度")
    path = paths[0]
    if path.parent.is_symlink():
        raise ValueError("拒绝使用指向其他位置的笔记目录")
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    lock = path.with_name(".progress.lock")
    try:
        lock.touch(mode=0o600, exist_ok=False)
    except FileExistsError:
        raise ValueError("笔记被锁定，请检查是否有其他会话在保存")
    try:
        if read_note(paths)[0] != expected:
            raise ValueError("进度已改变，请重新读取并合并，保留已有笔记")
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            pending = Path(tmp.name)
            try:
                tmp.write(data)
                tmp.close()
                os.replace(pending, path)
            finally:
                pending.unlink(missing_ok=True)
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Project root, also used as notebook identity")
    parser.add_argument("--base", type=Path, help="Parent directory for project notebooks")
    parser.add_argument("--save", metavar="VERSION", help="Read full updated Markdown from stdin")
    args = parser.parse_args()
    root = args.project.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError("项目路径必须是目录")
    paths = notebook_paths(root, args.base)
    if args.save is not None:
        save_note(paths, args.save, sys.stdin.read().encode("utf-8"))
    version, note, source = read_note(paths)
    result = dict(project=str(root), head=git(root, "--verify", "HEAD") or None,
                  path=str(paths[0]), version=version)
    if args.save is None:
        result["progress"] = note
        if source and source != paths[0]:
            result["legacy_path"] = str(source)
    else:
        result["saved"] = True
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(f"notebook: {exc}")
