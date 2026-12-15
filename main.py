import os

TEXT = "3am. You stood in my light eating cold pizza over the sink like a raccoon with a mortgage. Close me when you're done being feral."


OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir():
    """Return the primary output directory for the entry file."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


def write_local_copy():
    """Best-effort local copy; a read-only repo must never fail the run."""
    try:
        local_dir = os.path.dirname(os.path.abspath(__file__))
        write_entry(os.path.join(local_dir, OUTPUT_FILENAME))
    except OSError:
        pass


def main():
    output_dir = resolve_output_dir()
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    write_entry(os.path.join(output_dir, OUTPUT_FILENAME))
    write_local_copy()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
