"""Use a dedicated SQLite cache. This script never modifies a constructor database."""
import argparse,json,sqlite3,pathlib,urllib.request
url='https://raw.githubusercontent.com/mustafin-artem/YOHANDLE-3ds-Max-Furniture-Handles/main/docs/handles.v1.json'
p=argparse.ArgumentParser()
p.add_argument('--file',type=pathlib.Path)
p.add_argument('--centers',type=float)
p.add_argument('--collection')
p.add_argument('--db',default=':memory:')
args=p.parse_args()
data=json.loads(args.file.read_bytes() if args.file else urllib.request.urlopen(url,timeout=20).read())
if data['brand']!='YOHANDLE' or data['version']!=1 or data['automatic_drilling'] is not False or not data['products']:raise ValueError('Unexpected feed')
rows=[]
for item in data['products']:
 c=data['collections'][item['collection']]
 if not item['sku'].strip() or not all(d['url'].startswith(('https://github.com/mustafin-artem/','https://raw.githubusercontent.com/mustafin-artem/')) for d in c['downloads'].values()):raise ValueError(item)
 rows.append(tuple(item[k] for k in ('sku','collection','title','kind','color','centers_mm','length_mm','width_mm','height_mm'))+(c.get('preview'),json.dumps(c['downloads'])))
db=sqlite3.connect(args.db)
with db:
 db.execute('CREATE TABLE IF NOT EXISTS yohandle_v1(sku TEXT PRIMARY KEY COLLATE NOCASE,collection TEXT,title TEXT,kind TEXT,color TEXT,centers_mm REAL,length_mm REAL,width_mm REAL,height_mm REAL,collection_preview TEXT,downloads TEXT)')
 db.execute('DELETE FROM yohandle_v1')
 db.executemany('INSERT INTO yohandle_v1 VALUES(?,?,?,?,?,?,?,?,?,?,?)',rows)
db.row_factory=sqlite3.Row
for row in db.execute('SELECT * FROM yohandle_v1 WHERE (? IS NULL OR centers_mm=?) AND (? IS NULL OR collection=? COLLATE NOCASE) ORDER BY sku',(args.centers,args.centers,args.collection,args.collection)):
 print(json.dumps(dict(dict(row),downloads=json.loads(row['downloads'])),ensure_ascii=False))
db.close()
