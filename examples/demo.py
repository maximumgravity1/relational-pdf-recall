"""
demo.py - Minimal Proof of Concept for Relational PDF Recall
------------------------------------------------------------
Demonstrates:
1. Splitting a PDF into content "channels" (text only, for simplicity).
2. Hashing each channel for indexing.
3. Recombining into a reconstructed PDF (blank pages + metadata).

This is a *toy example*. Not production-ready.

License: Apache 2.0
"""

import hashlib
from PyPDF2 import PdfReader, PdfWriter

def hash_content(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()[:16]

def split_pdf_channels(pdf_path: str):
    reader = PdfReader(pdf_path)
    text_channel = []
    for page_num, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        text_channel.append((page_num, text, hash_content(text)))
    return {"text": text_channel}

def recombine_channels(channels: dict, output_path: str):
    writer = PdfWriter()
    for page_num, text, hashval in channels["text"]:
        writer.add_blank_page(width=612, height=792)
        writer.add_metadata({f"/page_{page_num}_hash": hashval})
    with open(output_path, "wb") as f:
        writer.write(f)

if __name__ == "__main__":
    input_pdf = "sample.pdf"
    output_pdf = "recombined.pdf"

    channels = split_pdf_channels(input_pdf)
    print("Channels extracted:", {k: len(v) for k, v in channels.items()})
    recombine_channels(channels, output_pdf)
    print(f"Recombined PDF written to {output_pdf}")
