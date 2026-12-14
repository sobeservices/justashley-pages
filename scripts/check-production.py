import hashlib, ssl, socket, subprocess, datetime
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from concurrent.futures import ThreadPoolExecutor
hosts=('ashleymolnar.com','www.ashleymolnar.com','ashleymolnar.pages.dev')
routes=('/','/services/','/experiences/','/robots.txt','/sitemap.xml','/assets/ashley-v6.css','/assets/static-form.js')
def get(url):
 return subprocess.check_output(['curl','--fail','--silent','--show-error','--location','--retry','2','--max-time','12',url])
def check(host):
 for route in routes:
  body=get('https://'+host+route)
  assert len(body)>0,(host,route)
  if route in routes[:3]: assert b'Just Ashley' in body,(host,route)
  if route=='/sitemap.xml': assert b'https://ashleymolnar.com/' in body
  print('PASS',host+route,hashlib.sha256(body).hexdigest()[:12],flush=True)
 with socket.create_connection((host,443),timeout=10) as raw:
  with ssl.create_default_context().wrap_socket(raw,server_hostname=host) as conn:
   cert=conn.getpeercert()
   days=(ssl.cert_time_to_seconds(cert['notAfter'])-datetime.datetime.now(datetime.timezone.utc).timestamp())/86400
   assert days>14,(host,days)
   print('PASS TLS',host,round(days),'days remaining',flush=True)
with ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(check,hosts))
class Links(HTMLParser):
 def __init__(self): super().__init__();self.links=set()
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('src','href') and v: self.links.add(v)
assets=set()
for route in routes[:3]:
 p=Links();p.feed(get('https://ashleymolnar.com'+route).decode())
 for val in p.links:
  u=urlsplit(urljoin('https://ashleymolnar.com'+route,val))
  if u.scheme=='https' and u.hostname=='ashleymolnar.com' and u.path:
   assets.add('https://'+u.netloc+u.path)
with ThreadPoolExecutor(max_workers=5) as pool: list(pool.map(get,sorted(assets)))
print('PASS',len(assets),'internal linked resources')
headers=subprocess.check_output(['curl','-fsS','--max-time','12','-D','-','-o','/dev/null','-X','OPTIONS','https://goldenk9.net/just-ashley/request','-H','Origin: https://ashleymolnar.com','-H','Access-Control-Request-Method: POST']).decode().lower()
assert 'access-control-allow-origin: https://ashleymolnar.com' in headers
print('PASS contact endpoint preflight; no live customer submission generated')
