"""Read selected public stock ZIP members via verified HTTP byte ranges."""
import hashlib,io,json,pathlib,re,urllib.request,zipfile
R=pathlib.Path(__file__).resolve().parents[1]
URL='https://mirrors-obs-2.lolinet.com/firmware/lenowow/2019/Tab_M10_HD/TB-X505X/TB-X505X_USR_S001149_2210181725_Q00015_ROW.zip'
SIZE=2419862484
class Remote(io.RawIOBase):
 def __init__(self):self.pos=0;self.cache=[];self.receipts=[];self.etag=None
 def seekable(self):return True
 def readable(self):return True
 def tell(self):return self.pos
 def seek(self,offset,whence=0):
  self.pos=offset if whence==0 else self.pos+offset if whence==1 else SIZE+offset
  if self.pos<0:raise ValueError('negative seek')
  return self.pos
 def read(self,n=-1):
  if n<0:n=SIZE-self.pos
  n=min(n,SIZE-self.pos)
  if n<=0:return b''
  for offset,b in self.cache:
   if offset<=self.pos and self.pos+n<=offset+len(b):
    result=b[self.pos-offset:self.pos-offset+n];self.pos+=n;return result
  start=(self.pos//65536)*65536;end=min(SIZE-1,max(start+65535,self.pos+n-1))
  assert end-start<160000000,'unbounded firmware retrieval prohibited'
  req=urllib.request.Request(URL,headers={'User-Agent':'Mozilla/5.0','Accept-Encoding':'identity','Range':f'bytes={start}-{end}'})
  with urllib.request.urlopen(req,timeout=40) as resp:
   assert resp.status==206,'server did not honor range'
   assert resp.headers['Content-Range']==f'bytes {start}-{end}/{SIZE}'
   etag=resp.headers.get('ETag')
   if self.etag is None:self.etag=etag
   assert self.etag==etag,'remote archive changed during recovery'
   data=resp.read(end-start+2);assert len(data)==end-start+1
   self.receipts.append({'start':start,'end':end,'size':len(data),'status':resp.status,'etag':etag,'last_modified':resp.headers.get('Last-Modified'),'sha256':hashlib.sha256(data).hexdigest()})
  self.cache.append((start,data));out=data[self.pos-start:self.pos-start+n];self.pos+=n;return out
def main():
 reader=Remote();target=R/'firmware/x505x/image';target.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(reader) as z:
  inventory=[{'name':i.filename,'size':i.file_size,'compressed':i.compress_size,'crc32':'%08x'%i.CRC,'offset':i.header_offset,'method':i.compress_type} for i in z.infolist()]
  (R/'raw/x505x-zip-inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
  selected=[]
  wanted={'boot.img','dtbo.img','recovery.img','build.prop','build_fingerprint.t','build_thumbprint.t','android-info.t','contents.x','CheckSum.ini','partition.x','rawprogram_upgrade.x'}
  for i in z.infolist():
   name=pathlib.PurePosixPath(i.filename).name
   if name not in wanted:continue
   assert i.file_size<=100000000
   data=z.read(i) # zipfile validates member CRC32 during decompression.
   (target/name).write_bytes(data)
   item={'archive_member':i.filename,'output':str((target/name).relative_to(R)),'size':len(data),'crc32':'%08x'%i.CRC,'sha256':hashlib.sha256(data).hexdigest()}
   selected.append(item);print('RECOVERED',name,len(data),item['sha256'],flush=True)
 receipt={'url':URL,'archive_size':SIZE,'etag':reader.etag,'full_archive_downloaded':False,'full_archive_sha256':None,'selected_members_crc_verified':True,'selected_members':selected,'http_range_receipts':reader.receipts,'downloaded_bytes':sum(x['size'] for x in reader.receipts)}
 (R/'raw/x505x-recovery-receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print('DOWNLOADED_BYTES',receipt['downloaded_bytes'])
if __name__=='__main__':main()
