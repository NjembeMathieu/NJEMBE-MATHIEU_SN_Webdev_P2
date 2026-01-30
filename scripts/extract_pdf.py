import sys
from PyPDF2 import PdfReader

if len(sys.argv) < 2:
    print("Usage: extract_pdf.py input.pdf [output.txt]")
    sys.exit(1)

input_path = sys.argv[1]
output_path = sys.argv[2] if len(sys.argv) > 2 else input_path + ".txt"

reader = PdfReader(input_path)
texts = []
for page in reader.pages:
    text = page.extract_text()
    if text:
        texts.append(text)

with open(output_path, "w", encoding="utf-8") as f:
    f.write("\n\n".join(texts))

print(f"Extracted text written to: {output_path}")
