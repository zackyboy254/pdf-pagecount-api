from flask import Flask, request, jsonify
from PyPDF2 import PdfReader, PdfWriter
import io
import base64

app = Flask(__name__)

# -------------------
# Pagecount endpoint
# -------------------
@app.route('/pagecount', methods=['POST'])
def pagecount():
    try:
        data = request.get_json()
        if not data or 'file' not in data:
            return jsonify({'error': 'Missing "file" in request body'}), 400

        content_b64 = data['file']
        file_bytes = base64.b64decode(content_b64)

        reader = PdfReader(io.BytesIO(file_bytes))
        return jsonify({'pages': len(reader.pages)})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# -------------------
# Split endpoint
# -------------------
@app.route('/split', methods=['POST'])
def split_pdf():
    try:
        data = request.get_json()
        if not data or 'file' not in data:
            return jsonify({'error': 'Missing "file" in request body'}), 400

        content_b64 = data['file']
        file_bytes = base64.b64decode(content_b64)

        reader = PdfReader(io.BytesIO(file_bytes))
        split_pages = []

        for page_num in range(len(reader.pages)):
            writer = PdfWriter()
            writer.add_page(reader.pages[page_num])

            output_stream = io.BytesIO()
            writer.write(output_stream)
            output_stream.seek(0)

            page_b64 = base64.b64encode(output_stream.read()).decode('utf-8')
            split_pages.append({
                'page': page_num + 1,
                'file': page_b64
            })

        return jsonify({'pages': split_pages})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
