"""Servidor opcional Python. Ejecutar: pip install flask pandas openpyxl && python app.py"""
from flask import Flask, send_from_directory
from pathlib import Path
app=Flask(__name__, static_folder=str(Path(__file__).parent.parent))
@app.route('/')
def home(): return send_from_directory(app.static_folder,'index.html')
@app.route('/<path:path>')
def files(path): return send_from_directory(app.static_folder,path)
if __name__=='__main__': app.run(host='0.0.0.0',port=8000,debug=True)
