"""
CLI entrypoint.
"""

from pathlib import Path

from logic.runner import run_xml2xlsx


def read_path(prompt: str) -> Path:
    """
    Read a file path from the user, stripping whitespace and the
    surrounding quotes that terminals may add when a file is dragged in.
    """

    raw = input(prompt).strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
        raw = raw[1:-1]
    return Path(raw)


def cli():
    """
    CLI main function.
    """

    file_path: Path = read_path("Enter XML file path to convert...\n")

    # Check if file is an XML
    while file_path.suffix != ".xml":
        file_path = read_path("Not an XML file. Enter a correct path...\n")

    run_xml2xlsx(file_path)

    input("Press Enter to exit...")


if __name__ == "__main__":
    cli()
