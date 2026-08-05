import json
import math
from pathlib import Path
import pandas as pd

SOURCE = Path(__file__).parent.parent / "upload" / "1 CONTENEDOR GENERAL.xlsx"
OUT = Path(__file__).parent / "data" / "dashboard_data.json"
OUT_JS = Path(__file__).parent / "data" / "dashboard_data.js"

def clean(v):
    if pd.isna(v) or str(v).strip().lower() in {"nan", "nat", "none"}: return ""
    return str(v).strip()

def phone(v):
    s = clean(v).replace('.0','')
    return s if any(c.isdigit() for c in s) else ""

def norm_country(v):
    x=clean(v).upper().replace('É','E')
    if x in {'MEXICO','MEXICO ','MX'}: return 'México'
    if x in {'USA','AMERICAN','ESTADOS UNIDOS','UNITED STATES'}: return 'Estados Unidos'
    if x == 'CANADA': return 'Canadá'
    return clean(v).title() if x else 'Sin país'

def normalize_phone_status(v):
    x=clean(v).lower().replace('ó','o')
    if not x: return 'Sin calificación'
    if 'correcto' in x: return 'Correcto'
    if 'no contesta' in x: return 'No contesta'
    if 'buz' in x: return 'Buzón'
    if 'no existe' in x or 'suspendido' in x or 'cambiado' in x: return 'No existe'
    if 'equivocado' in x: return 'Equivocado'
    if 'ocupado' in x: return 'Ocupado'
    if 'cuelga' in x or 'colgo' in x: return 'Cuelga'
    return 'Otra gestión'

def normalize_general(v):
    x=clean(v).lower().replace('á','a').replace('é','e').replace('í','i').replace('ó','o').replace('ú','u')
    if not x: return 'No calificado'
    if 'referido' in x: return 'Dio referido'
    if 'seguimiento' in x: return 'Seguimiento'
    if 'interesa' in x or x in {'ni','n.i.'}: return 'No le interesa'
    if 'localizado' in x or x in {'nc','nx','no contesto','no contesta','bz','buzon','cuelga','fs'}: return 'No localizado'
    if 'califica' in x or 'cotizacion' in x or 'socio pacifica' in x: return 'Califica / interés'
    if 'inactivo' in x: return 'Inactivo'
    return 'Otro resultado'

def normalize_rvt(v):
    x=clean(v).upper()
    if 'GABRIEL' in x and 'RAMIREZ' in x:
        return 'GABRIEL RAMÍREZ GARDUÑO'
    if 'ADRIANA' in x and ('SANCHES' in x or 'SANCHEZ' in x):
        return 'ADRIANA SANCHEZ OCAMPO'
    if 'JESSICA' in x and 'MENDEZ' in x:
        return 'JESSICA MARIANA MENDEZ FERNANDEZ'
    return x or 'SIN ASIGNAR'

book=pd.ExcelFile(SOURCE)
general=pd.read_excel(SOURCE, sheet_name='BD Socios General')
review=pd.read_excel(SOURCE, sheet_name='BASE REVIEW PRO 2026')

records=[]
for _,r in general.iterrows():
    phones=[]; statuses=[]
    for n in range(1,9):
        pcol = ['Telefono Casa 1','Telefono Casa 2','Telefono Oficina 1','Telefono Oficina 2','Telefono Celular 1','Telefono Celular 2','Telefono Fax 2'][n-1] if n<=7 else None
        c=f'Calificación Telefono {n}'
        if pcol and pcol in r and phone(r[pcol]): phones.append(phone(r[pcol]))
        if c in r and clean(r[c]): statuses.append(normalize_phone_status(r[c]))
    g=clean(r.get('Calificacion general del Socio.1')) or clean(r.get('Calificacion general del Socio'))
    records.append({'source':'Base General','contract':clean(r.get('CONTRATO')),'socio':clean(r.get('NOMBRE TITULAR')),'referido':'—','phone':phones[0] if phones else 'Sin teléfono','email':clean(r.get('Email 1')) or clean(r.get('Email 2')) or 'Sin correo','country':norm_country(r.get('PAÍS')),'rvt':normalize_rvt(r.get('RVT')),'phoneStatus':statuses[0] if statuses else 'Sin calificación','generalStatus':normalize_general(g),'comment':clean(r.get('Calificación Telefono 7'))})

for _,r in review.iterrows():
    ph=phone(r.get('Telefono'))
    records.append({'source':'Review Pro 2026','contract':clean(r.get('CONTRATO')) or clean(r.get('ID de base')),'socio':clean(r.get('NOMBRE  DE QUIEN REFIERE')) or 'Sin dato','referido':clean(r.get('NOMBRE DEL REFERIDO')) or 'Sin dato','phone':ph or 'Sin teléfono','email':'Sin correo','country':'Sin país','rvt':normalize_rvt(r.get('Asignacion RVT')),'phoneStatus':normalize_phone_status(r.get('Calificación Telefono 1')),'generalStatus':normalize_general(r.get('Calificacion general')),'comment':clean(r.get('Comentario adiconal'))})

payload={'generatedFrom':SOURCE.name,'records':records}
json.dump(payload, open(OUT,'w',encoding='utf-8'),ensure_ascii=False)
OUT_JS.write_text("document.head.insertAdjacentHTML('beforeend','<style>#generalChart{max-height:330px!important;min-height:300px!important}.panel:has(#generalChart){padding:28px 30px 34px!important;margin-top:28px!important}.panel:has(#generalChart) .panel-help{margin-top:24px!important;line-height:1.65!important}.panel:has(#generalChart) canvas{margin:12px 0 22px!important}.panel:has(#generalChart) .panel-title{margin-bottom:22px!important}</style>');window.DASHBOARD_DATA="+json.dumps(payload,ensure_ascii=False)+';window.fetch=()=>Promise.resolve({json:()=>Promise.resolve(window.DASHBOARD_DATA)});',encoding='utf-8')
print(f'{len(records)} records -> {OUT}')
