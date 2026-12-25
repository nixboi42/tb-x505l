import importlib.util, json, concurrent.futures
from pathlib import Path
s=importlib.util.spec_from_file_location('recovery',Path(__file__).with_name('recover_documents.py'))
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
urls={
 'halab-chip-download':'https://support.halabtech.com/index.php?a=downloads&b=file&c=download&id=641497',
 'fcc-official-4255826':'https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=4255826',
 'device-report-index':'https://device.report/lenovo/tbx505f',
 'fccid-photos-index':'https://fccid.io/O57TBX505F/Internal-Photos/Internal-photos-part-3-4255889',
 'fcc-external-device-report':'https://device.report/m/cfab9061621e9af0184db3953e50582279dd10d4eb3d4a591182887cb47dfe33.pdf',
 'lenovo-fru-x505x':'https://pcsupport.lenovo.com/us/en/products/tablets/m-series-tablets/tab-m10-hd/za4k/parts',
 'x505x-market-photo':'https://www.ebay.com/itm/133574674093',
}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as p:
 records=list(p.map(m.fetch,urls.items()))
(m.ROOT/'raw/download-followup-receipt.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print(json.dumps(records,indent=2))
