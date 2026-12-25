from html.parser import HTMLParser
from pathlib import Path
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag in ('a','iframe','img'):
   u=a.get('href',a.get('src',''))
   if any(k in u for k in ('.pdf','/m/','download','Download','document.php')): print(tag,u)
p=Path(__file__).resolve().parents[1]/'raw/fccid-photos-index.html'
Links().feed(p.read_text())
