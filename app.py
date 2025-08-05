from flask import Flask, request, jsonify
from PyPDF2 import PdfReader
import io
import base64

app = Flask(__name__)

@app.route('/pagecount', methods=['POST'])
def pagecount():
    try:
        content_b64 = request.json['file']
        file_bytes = base64.b64decode(content_b64)
        reader = PdfReader(io.BytesIO(file_bytes))
        return jsonify({'pages': len(reader.pages)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
