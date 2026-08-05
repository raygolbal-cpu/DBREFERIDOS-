# Panel de Referidos

Dashboard específico de la oficina de Referidos. Las fuentes se visualizan por separado:

- **Base General:** `BD Socios General`
- **Review Pro 2026:** `BASE REVIEW PRO 2026`

## Abrir

Para vista rápida, abra `index.html` desde un servidor local. Con Python:

```bash
cd referidos_dashboard
python -m http.server 8000
```

Después abra `http://localhost:8000`.

Para PHP/XAMPP, copie la carpeta al directorio público y abra `index.html`. `server/api.php` queda disponible si después se desea usar el JSON desde PHP.

## Actualizar los datos

1. Sustituya el archivo fuente en `../upload/1 CONTENEDOR GENERAL.xlsx`.
2. Ejecute `python build_data.py` desde esta carpeta.
3. Recargue el navegador.

### Criterios de lectura

- Una calificación telefónica vacía se presenta como **Sin calificación**.
- Una calificación general vacía se presenta como **No calificado**.
- En Review Pro se normalizan abreviaturas operativas: `NC`, `NX`, `BZ`, `No contestó` y similares se agrupan como **No localizado**; `NI` como **No le interesa**; y registros de cotización/socio como **Califica / interés**.
- La tabla muestra un teléfono disponible/contactado por registro para mantener una vista limpia.
