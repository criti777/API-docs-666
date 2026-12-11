"""Verify relevant phase-one document bodies before a comparison."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    root = parser.parse_args().batch.resolve()
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    bad = False
    for doc in manifest["documents"]:
        if doc["vendor"] not in {"huawei", "zhipu", "deepseek"}:
            continue
        if doc["vendor"] == "zhipu" and doc["protocol"] == "anthropic":
            continue
        if doc["status"] != "success":
            print("缺口", doc["source_id"], doc.get("error"))
            continue
        path = (root / doc["path"]).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            print("路径异常", doc["source_id"])
            bad = True
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != doc["sha256"]:
            print("哈希不符", doc["source_id"])
            bad = True
            continue
        print("已核对", doc["source_id"], doc["path"])
    return int(bad)


if __name__ == "__main__":
    raise SystemExit(main())
