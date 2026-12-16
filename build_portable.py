from pathlib import Path
import base64
p=Path(__file__).resolve().parent
h=(p/'index.html').read_text()
h=h.replace('<link rel="manifest" href="manifest.webmanifest">','')
icon='data:image/svg+xml;base64,'+base64.b64encode((p/'icon.svg').read_bytes()).decode()
h=h.replace('href="icon.svg"',f'href="{icon}"').replace('src="icon.svg"',f'src="{icon}"')
h=h.replace('<link rel="stylesheet" href="style.css">','<style>\n'+(p/'style.css').read_text()+'\n</style>')
for f in ('model.js','app.js'):
    h=h.replace(f'<script src="{f}"></script>','<script>\n'+(p/f).read_text()+'\n</script>')
(p/'Trade-off Studio.html').write_text(h)
