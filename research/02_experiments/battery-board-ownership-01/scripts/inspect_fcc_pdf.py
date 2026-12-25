from pathlib import Path
import json,pdfplumber
from PIL import Image,ImageOps,ImageDraw
root=Path(__file__).resolve().parents[1]
out=root/'documents/fcc-photo-review'; out.mkdir(exist_ok=True)
with pdfplumber.open(root/'documents/fccid-public-pdf-candidate.pdf') as doc:
 pages=[]; thumbs=[]
 for n,p in enumerate(doc.pages,1):
  t=p.extract_text() or ''; pages.append({'pdf_page':n,'text':t})
  im=p.to_image(resolution=120).original.convert('RGB'); im.save(out/('page-%02d.png'%n))
  im.thumbnail((320,440)); tile=Image.new('RGB',(340,480),'white'); tile.paste(im,((340-im.width)//2,30))
  ImageDraw.Draw(tile).text((10,10),'PDF page %d'%n,fill='black'); thumbs.append(tile)
 sheet=Image.new('RGB',(340*5,480*4),'#dddddd')
 for i,tile in enumerate(thumbs): sheet.paste(tile,((i%5)*340,(i//5)*480))
 sheet.save(out/'contact-sheet.png')
 (out/'extracted-text.json').write_text(json.dumps({'pages':pages,'metadata':doc.metadata},indent=2),encoding='utf-8')
 print(json.dumps(pages,indent=2))
