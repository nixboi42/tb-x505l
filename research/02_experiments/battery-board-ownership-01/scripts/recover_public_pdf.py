import importlib.util, json, concurrent.futures
from pathlib import Path
s=importlib.util.spec_from_file_location('recovery',Path(__file__).with_name('recover_documents.py'))
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
# Public content-addressed PDF path derived from the page's published SHA-256.
# This is a candidate URL, not an observed download link; record success or error.
urls={
 'fccid-public-pdf-candidate':'https://fccid.io/m/07536747d39113f4197949b34d686b851b8da28aaef0c7753c4bb9eb9bf6e034.pdf',
 'fccid-legacy-document-candidate':'https://fccid.io/document.php?id=4255889',
 'easyfirmware-circuit-search':'https://easy-firmware.com/index.php?a=downloads&b=search&keyword=Lenovo_TB-X505_Circuit_schematic',
 'halab-schematic-detail':'https://support.halabtech.com/index.php?a=downloads&b=file&id=197858',
}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as p: records=list(p.map(m.fetch,urls.items()))
(m.ROOT/'raw/download-public-pdf-receipt.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print(json.dumps(records,indent=2))
