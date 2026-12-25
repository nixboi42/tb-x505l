"""Mechanical adaptation of already reviewed validators, no module modification."""
from pathlib import Path
root=Path.cwd()
old_digest='6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853'
new_digest='d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd'
for name in ['validate.py','abi.py']:
    text=(root/'session-files'/('probe06-'+name)).read_text()
    text=text.replace('scanout-build-06','dsi-video-build-07').replace('PROBE06','PROBE07')
    text=text.replace(old_digest,new_digest)
    with (root/'session-files'/('probe07-'+name)).open('x',newline='\n') as f:f.write(text)
