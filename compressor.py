
import subprocess
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

HUFFMAN_EXECUTABLE = BASE_DIR / "huffArchiver" / "huffArchiver"

TIMEOUT_SECONDS = 120


class CompressionError(Exception):
    """Raised when the Huffman executable fails."""


def _run_huffman(args: list[str]) -> None:
    if not HUFFMAN_EXECUTABLE.is_file():
        raise CompressionError(
            f"Huffman executable not found: {HUFFMAN_EXECUTABLE}"
        )

    try:
        result = subprocess.run(
            [str(HUFFMAN_EXECUTABLE), *args],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            check=False,
        )

    except subprocess.TimeoutExpired as exc:
        raise CompressionError(
            "Huffman operation timed out."
        ) from exc

    except OSError as exc:
        raise CompressionError(
            f"Could not execute Huffman program: {exc}"
        ) from exc

    if result.returncode != 0:
        error_message = result.stderr.strip() or result.stdout.strip()

        raise CompressionError(
            error_message or
            f"Huffman program exited with code {result.returncode}"
        )


def compress_file(
    input_path: Path,
    output_path: Path,
    symbol_size: int,
) -> None:

    if symbol_size not in (1, 2, 3, 4):
        raise ValueError("Symbol size must be between 1 and 4.")

    _run_huffman([
        "compress",
        str(input_path),
        str(output_path),
        str(symbol_size),
    ])

    if not output_path.is_file():
        raise CompressionError(
            "Compression finished but output file was not created."
        )


def decompress_file(
    input_path: Path,
    output_path: Path,
) -> None:

    _run_huffman([
        "decompress",
        str(input_path),
        str(output_path),
    ])

    if not output_path.is_file():
        raise CompressionError(
            "Decompression finished but output file was not created."
        )
