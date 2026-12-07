
import shutil
import tempfile
from pathlib import Path

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_file,
)
from werkzeug.utils import secure_filename

from compressor import (
    CompressionError,
    compress_file,
    decompress_file,
)


BASE_DIR = Path(__file__).resolve().parent

TEMP_DIR = BASE_DIR / "temp"
TEMP_DIR.mkdir(exist_ok=True)

MAX_UPLOAD_SIZE = 50 * 1024 * 1024  # 50 MB

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_SIZE


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/compressor")
def compressor():
    return render_template("compressor.html")


def process_upload(mode: str):
    uploaded_file = request.files.get("file")

    if uploaded_file is None or not uploaded_file.filename:
        return jsonify({"error": "No file uploaded."}), 400

    original_name = secure_filename(uploaded_file.filename)

    if not original_name:
        return jsonify({"error": "Invalid filename."}), 400

    # Create an isolated directory for this request.
    job_dir = Path(tempfile.mkdtemp(dir=TEMP_DIR))

    input_path = job_dir / "input_file"
    output_path = job_dir / "output_file"

    try:
        uploaded_file.save(input_path)

        if mode == "compress":
            symbol_size = request.form.get("symbol_size", type=int)

            if symbol_size not in (1, 2, 3, 4):
                raise ValueError(
                    "Symbol size must be between 1 and 4."
                )

            compress_file(
                input_path,
                output_path,
                symbol_size,
            )

            download_name = f"{original_name}.huff"

        else:
            decompress_file(
                input_path,
                output_path,
            )

            # The original filename is not stored in the archive.
            download_name = "decompressed_file.bin"

        response = send_file(
            output_path,
            as_attachment=True,
            download_name=download_name,
            mimetype="application/octet-stream",
        )

        # Remove temporary files after the response is closed.
        response.call_on_close(
            lambda: shutil.rmtree(job_dir, ignore_errors=True)
        )

        return response

    except (ValueError, CompressionError) as exc:
        shutil.rmtree(job_dir, ignore_errors=True)

        return jsonify({"error": str(exc)}), 422

    except Exception:
        shutil.rmtree(job_dir, ignore_errors=True)
        app.logger.exception("File processing failed")

        return jsonify({
            "error": "An internal error occurred."
        }), 500


@app.route("/api/compress", methods=["POST"])
def api_compress():
    return process_upload("compress")


@app.route("/api/decompress", methods=["POST"])
def api_decompress():
    return process_upload("decompress")


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "File is too large. Maximum size is 50 MB."
    }), 413


if __name__ == "__main__":
    app.run(debug=True)
