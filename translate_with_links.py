"""Run the upstream CLI and show the output paths after its progress display closes."""

import asyncio
import logging
import os
import sys
from pathlib import Path


class ResultPaths(logging.Handler):
    def __init__(self):
        super().__init__()
        self.files = {}

    def emit(self, record):
        # Read the upstream result messages before Rich wraps long paths for display.
        field, separator, filename = record.getMessage().lstrip().partition(": ")
        if separator and field in ("Mono PDF", "Dual PDF") and filename != "None":
            self.files[Path(filename).absolute()] = field


def print_path(label, path):
    shown = str(path)
    if not shown.isprintable():
        shown = repr(shown)
    if sys.stdout.isatty() and os.environ.get("TERM") != "dumb":
        # OSC 8 carries a percent-encoded file URI and displays the readable path.
        shown = f"\033]8;;{path.as_uri()}\033\\{shown}\033]8;;\033\\"
    print(f"{label}  {shown}")


def run():
    from pdf2zh_next.main import main

    results = ResultPaths()
    logger = logging.getLogger("pdf2zh_next.high_level")
    logger.addHandler(results)
    try:
        status = asyncio.run(main())
    finally:
        logger.removeHandler(results)

    files = {path: field for path, field in results.files.items() if path.is_file()}
    if status == 0 and files:
        print("\n翻译结果")
        for directory in dict.fromkeys(path.parent for path in files):
            print_path("输出目录", directory)
        for path, field in files.items():
            print_path("单语译本" if field == "Mono PDF" else "双语对照", path)
    return status


if __name__ == "__main__":
    sys.exit(run())
