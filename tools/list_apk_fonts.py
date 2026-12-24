#!/usr/bin/env python3
"""List font files inside a user-provided APK without extracting or uploading them."""

import argparse
import json
import zipfile
from pathlib import PurePosixPath


FONT_EXTENSIONS = {".ttf", ".otf", ".woff", ".woff2"}


def main():
    parser = argparse.ArgumentParser(
        description="List font-file paths inside an APK (no extraction)."
    )
    parser.add_argument("apk", help="Path to the APK on your device/computer")
    parser.add_argument("--json", dest="json_path", help="Optional path for a JSON report")
    args = parser.parse_args()

    with zipfile.ZipFile(args.apk, "r") as archive:
        fonts = sorted(
            name for name in archive.namelist()
            if PurePosixPath(name).suffix.lower() in FONT_EXTENSIONS
        )

    report = {"apk": PurePosixPath(args.apk).name, "font_count": len(fonts), "files": fonts}
    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.json_path:
        with open(args.json_path, "w", encoding="utf-8") as output:
            json.dump(report, output, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
