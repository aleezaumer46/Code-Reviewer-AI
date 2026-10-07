import sys
from pathlib import Path
try:
    import PyPDF2
except Exception as e:
    print("IMPORT_ERROR", e)
    sys.exit(1)
path = Path(r"d:\DecodeLab\Generative AI Projects\Code-Reviewer-AI\documentation\Generative AI project 4.pdf")
print("exists", path.exists())
reader = PyPDF2.PdfReader(str(path))
print("pages", len(reader.pages))
for i, pg in enumerate(reader.pages[:12], 1):
    text = pg.extract_text() or ""
    print("--- PAGE", i, "---")
    print(text[:8000])
