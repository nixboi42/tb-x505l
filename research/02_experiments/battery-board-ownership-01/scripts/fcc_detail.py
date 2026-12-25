from pathlib import Path
import pdfplumber
root=Path(__file__).resolve().parents[1]
with pdfplumber.open(root/'documents/fccid-public-pdf-candidate.pdf') as doc:
 for n in (3,5,6,17,18):
  p=doc.pages[n-1]
  p.crop((55,145,540,470)).to_image(resolution=260).original.save(root/('documents/fcc-photo-review/detail-%02d.png'%n))
