from pathlib import Path
import sys, re
from xml.sax.saxutils import escape
p=Path(__file__).parent
base=sys.argv[1].rstrip('/')
assert base.startswith('https://'), 'Indiquer une URL HTTPS complète'
urls=[]
for f in sorted(p.rglob('index.html')):
 rel=f.relative_to(p).as_posix().removesuffix('index.html')
 url=base+'/'+rel
 t=f.read_text(); t=re.sub(r'<link rel="canonical"[^>]*>','',t); t=t.replace('</head>',f'<link rel="canonical" href="{escape(url)}"></head>'); f.write_text(t)
 urls.append(url)
(p/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(u)+'</loc></url>' for u in urls)+'</urlset>')
(p/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
