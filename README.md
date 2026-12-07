# Personal Website

A personal portfolio website built with **HTML, Tailwind CSS, Python, and Flask**.

The website contains information about me, my interests, and my projects. It also includes a file compression and decompression tool powered by my own implementation of the **Huffman coding algorithm in C**.

## Features

- **Personal portfolio** — introduction, biography, interests, and contact information.
- **Huffman Compressor** — compress files using Huffman coding.
- **File Decompressor** — restore files from previously generated archives.
- **Configurable symbol size** — choose between 1, 2, 3, or 4 bytes per symbol when compressing.
- **Temporary file storage** — uploaded and processed files are stored temporarily and removed after processing.

## Technologies

- HTML5
- Tailwind CSS
- JavaScript
- Python 3
- Flask
- C
- GCC and Make

## Project Structure

```text
.
├── app.py
├── compressor.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── compressor.html
├── static/
│   ├── images/
│   │   └── photo.jpg
│   └── js/
│       └── compressor.js
├── huffArchiver/
│   ├── src/
│   ├── Makefile
│   └── huffArchiver
└── temp/
```

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3
- GCC
- Make

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Build the Huffman archiver

Compile the C program before starting the Flask application:

```bash
cd huffArchiver
make
cd ..
```

### 3. Set up the Python environment

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python3 app.py
```

Open the website in your browser:

```text
http://127.0.0.1:5000
```

The compressor is available at:

```text
http://127.0.0.1:5000/compressor
```

## Huffman Compressor

The compressor uses a custom C implementation of Huffman coding.

It supports three operations:

- **Compression** — encodes an input file and produces a `.huff` archive.
- **Decompression** — restores the original file from a `.huff` archive.
- **Variable symbol size** — compression can operate on symbols of 1, 2, 3, or 4 bytes.

The archive stores the metadata required for decompression, including the original file size, symbol size, and Huffman code lengths.

The Flask application handles file uploads and downloads, while the actual compression and decompression are performed by the C executable.

## Notes

- The maximum upload size is 50 MB.
- The Huffman executable must be compiled before running the Flask application.
- Decompressed files are downloaded as `decompressed_file.bin`.
- Uploaded and processed files are stored temporarily.
- Tailwind CSS is loaded through its CDN.

## License

See [LICENSE](LICENSE) for details.
