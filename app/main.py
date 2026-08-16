from fastapi import FastAPI,HTTPException,UploadFile,File
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .core import Platform
app=FastAPI(title='Operations Intelligence Platform');platform=Platform()
class ImportBody(BaseModel):csv_text:str
@app.get('/health')
def health():return {'status':'ok','service':'operations-intelligence-platform','lan_ready':True}
@app.get('/api/dashboard')
def dashboard():return platform.dashboard()
@app.post('/api/import')
def import_records(p:ImportBody):return platform.import_csv(p.csv_text)
@app.post('/api/alerts/{alert_id}/resolve')
def resolve(alert_id:int):
 try:return platform.resolve(alert_id)
 except ValueError as e:raise HTTPException(404,str(e))
app.mount('/',StaticFiles(directory='public',html=True),name='public')
