# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML==6.0.1"]
# ///
"""Inspect or clone the sibling repositories listed in repositories.yaml."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import yaml


def git(directory, *args):
    return subprocess.run(
        ["git", "-C", str(directory), *args],
        check=True,
        stdout=subprocess.PIPE,
        encoding="utf-8",
        errors="replace",
    ).stdout.strip()


def show_status(path, revision):
    root = git(path, "rev-parse", "--show-toplevel")
    if Path(root).resolve() != path.resolve():
        raise ValueError("独立したGit作業ツリーではありません")

    try:
        head = git(path, "rev-parse", "--verify", "--quiet", "HEAD")
    except subprocess.CalledProcessError as exc:
        if exc.returncode != 1:
            raise
        head = None
    print(f"  HEAD {head or '未コミット'}")
    print(git(path, "status", "--short", "--branch", "--untracked-files=normal"))
    if revision and revision.lower() != head:
        print(f"  指定コミットと不一致: {revision}")
        return False
    return True


def clone_repository(path, url, revision):
    # Clone and verify before publishing the new checkout in the workspace.
    with TemporaryDirectory(prefix=f".{path.name}-", dir=path.parent) as temporary:
        checkout = Path(temporary) / "checkout"
        git(path.parent, "clone", "--", url, str(checkout))
        if revision:
            git(checkout, "checkout", "--detach", revision)
        # POSIX rename can replace an empty directory, so reserve the name first.
        # On Windows, rename fails if the destination already exists.
        if os.name == "nt":
            checkout.rename(path)
        else:
            path.mkdir()
            try:
                checkout.rename(path)
            except OSError:
                path.rmdir()
                raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("status", "clone"))
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "repositories.yaml",
    )
    args = parser.parse_args()
    try:
        manifest = args.manifest.resolve()
        config = yaml.safe_load(manifest.read_text(encoding="utf-8"))
        if config["schema_version"] != 1 or config["workspace_layout"] != "siblings":
            raise ValueError("未対応のマニフェスト形式です")
        workspace = manifest.parent.parent
        repositories = config["repositories"]
        if not isinstance(repositories, dict):
            raise ValueError("repositoriesにはリポジトリのマッピングを指定してください")
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
        parser.error(str(exc))

    success = True
    for name, entry in repositories.items():
        print(f"{name}:", flush=True)
        try:
            if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", name):
                raise ValueError("無効なリポジトリ名です")
            path = manifest.parent if name == "hotwire-cnc" else workspace / name
            url = entry["url"]
            revision = entry["revision"]
            if revision is not None and not re.fullmatch(r"[0-9a-fA-F]{40}", revision):
                raise ValueError("revisionには40桁のコミットSHAを指定してください")

            if path.exists() or path.is_symlink():
                if args.command == "clone":
                    print("  既存のため取得をスキップ")
                elif not show_status(path, revision):
                    success = False
            elif not url:
                print("  URL未設定")
            elif args.command == "status":
                print("  未取得")
            else:
                clone_repository(path, url, revision)
                print("  取得完了")
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
            print(f"  エラー: {exc}", file=sys.stderr, flush=True)
            success = False
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
