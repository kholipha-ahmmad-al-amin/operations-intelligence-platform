from fastapi.testclient import TestClient
from app.main import app
c=TestClient(app)
def test_health_and_kpis():d=c.get('/api/dashboard').json();assert c.get('/health').json()['lan_ready'] and d['category_totals']['revenue']==12500
def test_csv_import_creates_alert_and_audit():r=c.post('/api/import',json={'csv_text':'category,amount,owner\nrevenue,15000,finance\nsupport,200,service\n'});assert r.status_code==200;d=c.get('/api/dashboard').json();assert len(d['alerts'])>=1 and any(x['action']=='records.imported' for x in d['audit'])
def test_alert_resolution():d=c.get('/api/dashboard').json();assert c.post(f"/api/alerts/{d['alerts'][0]['id']}/resolve").status_code==200
def test_static_client():assert c.get('/').status_code==200
