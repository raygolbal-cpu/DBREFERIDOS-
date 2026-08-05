from pathlib import Path
import json

root=Path(__file__).parent
html=(root/'index.html').read_text(encoding='utf-8')
css=(root/'assets/css/styles.css').read_text(encoding='utf-8')
js=(root/'assets/js/app.js').read_text(encoding='utf-8')
data=(root/'data/dashboard_data.json').read_text(encoding='utf-8')
js=js.replace("fetch('data/dashboard_data.json').then(r=>r.json()).then(d=>{raw=d.records;let rv=[...new Set(raw.map(r=>r.rvt))].sort();document.querySelector('#rvtFilter').innerHTML+=[...rv].map(v=>`<option>${v}</option>`).join('');render();});", "const embeddedData=JSON.parse(document.getElementById('dashboard-data').textContent);raw=embeddedData.records;let rv=[...new Set(raw.map(r=>r.rvt))].sort();document.querySelector('#rvtFilter').innerHTML+=[...rv].map(v=>`<option>${v}</option>`).join('');render();")
html=html.replace('<link href="assets/css/styles.css" rel="stylesheet">',f'<style>{css}</style>')
html=html.replace('<script src="assets/js/app.js"></script>',f'<script id="dashboard-data" type="application/json">{data}</script><script>{js}</script>')
(root/'Panel_Referidos.html').write_text(html,encoding='utf-8')
print('Panel_Referidos.html creado')
