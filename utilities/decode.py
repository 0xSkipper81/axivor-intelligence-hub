"""python3 decode.py result.json export.xlsx · reads the complete response, never a quote."""
import base64,hashlib,json,sys
with open(sys.argv[1],'rb') as f:
    data=f.read(2097153)
if len(data)>2097152:raise ValueError('oversized response')
r=json.loads(data)
m=r['manifest']
b=base64.b64decode(r['xlsx_base64'],validate=True)
if not (m['mime']=='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' and m['filename']=='export-1.xlsx' and b.startswith(b'PK\003\004') and len(b)==m['bytes']<=1500000 and hashlib.sha256(b).hexdigest()==m['sha256']):
    raise ValueError('integrity check failed')
with open(sys.argv[2],'xb') as f:f.write(b)
print('Saved',len(b),'verified bytes')
