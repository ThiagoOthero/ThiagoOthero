"""Junta os PDFs da pasta "arquivos", em ordem alfabética, em "PDF Final.pdf"."""
import os

from pypdf import PdfWriter

final = PdfWriter()

for arquivo in sorted(os.listdir("arquivos")):
    if arquivo.lower().endswith(".pdf"):
        final.append(f"arquivos/{arquivo}")

final.write("PDF Final.pdf")
