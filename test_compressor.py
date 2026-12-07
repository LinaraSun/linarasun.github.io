
from pathlib import Path
from tempfile import TemporaryDirectory

from compressor import compress_file, decompress_file


def test_round_trip():
    # 4096 bytes: divisible by all supported symbol sizes.
    original_data = bytes(range(256)) * 16 + b'\x00'

    with TemporaryDirectory(prefix="huffman test ") as temp:
        directory = Path(temp)

        original = directory / "original file.bin"
        compressed = directory / "compressed.huff"
        decompressed = directory / "decompressed file.bin"

        original.write_bytes(original_data)

        for symbol_size in (1, 2, 3, 4):
            compressed.unlink(missing_ok=True)
            decompressed.unlink(missing_ok=True)

            print(f"\nTesting symbol size: {symbol_size}")

            compress_file(
                original,
                compressed,
                symbol_size,
            )

            print(f"Original size:   {original.stat().st_size}")
            print(f"Compressed size: {compressed.stat().st_size}")

            decompress_file(
                compressed,
                decompressed,
            )

            assert original.read_bytes() == decompressed.read_bytes(), (
                f"Round-trip failed for symbol size {symbol_size}"
            )

            print("Round-trip successful!")


if __name__ == "__main__":
    test_round_trip()
