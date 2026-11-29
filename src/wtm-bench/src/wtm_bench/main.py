"""Generate the pinned public bench split; no model API is called."""
import argparse
from pathlib import Path
from .adapter import WTMBenchAdapter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--upstream-dir", type=Path, required=True)
    parser.add_argument("--bench-parquet", type=Path, required=True)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--task-ids", nargs="+")
    parser.add_argument("--overwrite", action="store_true")
    WTMBenchAdapter(**vars(parser.parse_args())).run()


if __name__ == "__main__":
    main()
