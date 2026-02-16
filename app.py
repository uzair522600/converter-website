import os
import subprocess
from flask import Flask, request, render_template_string, send_from_directory
from pdf2docx import Converter

app = Flask(__name__)

# HTML for the website
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Multi-Tool Converter</title>
</head>
<body>
    <h1>Multi-Tool File Converter</h1>

    <h2>PDF → Word</h2>
    <form action="/pdf-to-word" method="POST" enctype="multipart/form-data">
        <input type="file" name="file" accept=".pdf">
        <input type="submit" value="Convert PDF to Word">
    </form>
    {% if pdf_word %}
        <p>Converted file: <a href="/uploads/{{ pdf_word }}" target="_blank">{{ pdf_word }}</a></p>
    {% endif %}

    <h2>Word → PDF</h2>
    <form action="/word-to-pdf" method="POST" enctype="multipart/form-data">
        <input type="file" name="file" accept=".docx">
        <input type="submit" value="Convert Word to PDF">
    </form>
    {% if word_pdf %}
        <p>Converted file: <a href="/uploads/{{ word_pdf }}" target="_blank">{{ word_pdf }}</a></p>
    {% endif %}
</body>
</html>
"""

# Upload folder
UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Home page
@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

# PDF → Word
@app.route("/pdf-to-word", methods=["POST"])
def pdf_to_word():
    pdf_word = None
    file = request.files["file"]
    if file:
        filename = file.filename
        upload_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(upload_path)

        # Convert PDF to Word
        docx_file = os.path.join(UPLOAD_FOLDER, filename.replace(".pdf", ".docx"))
        cv = Converter(upload_path)
        cv.convert(docx_file)
        cv.close()

        pdf_word = os.path.basename(docx_file)

    return render_template_string(HTML_PAGE, pdf_word=pdf_word)

# Word → PDF
@app.route("/word-to-pdf", methods=["POST"])
def word_to_pdf():
    word_pdf = None
    file = request.files["file"]
    if file:
        filename = file.filename
        upload_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(upload_path)

        # Convert Word to PDF using LibreOffice
        pdf_file = os.path.join(UPLOAD_FOLDER, filename.replace(".docx", ".pdf"))
        subprocess.run([
            "C:\\Program Files\\LibreOffice\\program\\soffice",
            "--headless",
            "--convert-to", "pdf",
            upload_path,
            "--outdir", os.path.abspath(UPLOAD_FOLDER)
        ])

        word_pdf = os.path.basename(pdf_file)

    return render_template_string(HTML_PAGE, word_pdf=word_pdf)

# Serve uploaded files
@app.route("/uploads/<path:filename>")
def download_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

# Run server
if __name__ == "__main__":
    app.run(debug=True)
