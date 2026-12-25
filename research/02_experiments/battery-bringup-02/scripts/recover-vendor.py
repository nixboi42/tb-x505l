import hashlib,json,pathlib,struct,urllib.request,zlib
R=pathlib.Path(__file__).resolve().parents[1]
receipt=json.loads((R/'raw/x505x-recovery-receipt.json').read_text())
inventory=json.loads((R/'raw/x505x-zip-inventory.json').read_text())
item=next(x for x in inventory if x['name'].endswith('/image/vendor.img'))
url=receipt['url'];offset=item['offset'];etag=receipt['etag']
def request(start,end):
 req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept-Encoding':'identity','Range':f'bytes={start}-{end}'})
 r=urllib.request.urlopen(req,timeout=40)
 assert r.status==206 and r.headers['Content-Range']==f'bytes {start}-{end}/{receipt["archive_size"]}'
 assert r.headers.get('ETag')==etag
 return r
with request(offset,offset+65535) as response:head=response.read()
assert head[:4]==b'PK\x03\x04'
name_len,extra_len=struct.unpack_from('<HH',head,26)
start=offset+30+name_len+extra_len;end=start+item['compressed']-1
assert item['method']==8
dest=R/'firmware/x505x/image/vendor.img';digest=hashlib.sha256();compressed_sha=hashlib.sha256();crc=0;size=0;received=0;dec=zlib.decompressobj(-15)
with request(start,end) as response,dest.open('xb') as out:
 while True:
  b=response.read(1024*1024)
  if not b:break
  received+=len(b);compressed_sha.update(b);data=dec.decompress(b)
  out.write(data);digest.update(data);crc=zlib.crc32(data,crc);size+=len(data)
 data=dec.flush();out.write(data);digest.update(data);crc=zlib.crc32(data,crc);size+=len(data)
assert received==item['compressed'] and size==item['size'] and '%08x'%crc==item['crc32'] and dec.eof
result={'url':url,'etag':etag,'archive_member':item['name'],'start':start,'end':end,'compressed_size':received,'compressed_range_sha256':compressed_sha.hexdigest(),'size':size,'sha256':digest.hexdigest(),'crc32':'%08x'%crc,'crc_verified':True}
(R/'raw/x505x-vendor-recovery-receipt.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
