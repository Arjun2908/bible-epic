"""Put page and data together as the public website. usage: site.py DATA_DIR OUT_DIR ADDRESS [listed]
Copies real files (Pages follows no links), adds what only the website needs, and stops if anything is missing or too big. Without `listed` search engines are asked to stay away."""
import sys,os,shutil,json
D,O,URL=sys.argv[1:4]; URL=URL.rstrip('/')+'/'; W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','web')
shutil.rmtree(O,ignore_errors=True); shutil.copytree(D,O); shutil.copytree(W,O,dirs_exist_ok=True)
p=O+'/index.html'; h=open(p,encoding='utf-8').read(); assert h.count('</title>')==1
d='The story of the whole Bible as one painting: 19,989 AI-made paintings, a map of the land, and the Berean Standard Bible read aloud.'
x=f'''\n<link rel="canonical" href="{URL}">\n<link rel="icon" href="share.jpg">\n<meta property="og:type" content="website"><meta property="og:title" content="Emmaus: the whole Bible, as one painting"><meta property="og:description" content="{d}"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}share.jpg"><meta name="twitter:card" content="summary_large_image">'''
if 'listed' not in sys.argv[4:]: x+='\n<meta name="robots" content="noindex">'
open(p,'w',encoding='utf-8').write(h.replace('</title>','</title>'+x)); open(O+'/.nojekyll','w').close()
X=json.load(open(O+'/index.json')); n=len(X['parts']); miss=[f'{k}/{i}.webp' for i in range(n) for k in 'pmha' if not os.path.exists(f'{O}/{k}/{i}.webp')]
miss+=[f for f in ('find.json','films.json','land.json','lives.json','loudness.json','micro.webp','start.webp','faces.webp','echo.webp','share.jpg','next/index.html','next/ui.json','next/look.json','next/ribbon.webp') if not os.path.exists(f'{O}/{f}')]
z=sum(os.path.getsize(os.path.join(a,f)) for a,_,F in os.walk(O) for f in F); print(f'{n} parts, {z/1e6:.1f} MB, missing: {miss or "nothing"}')
sys.exit(bool(miss) or z>=1e9)
