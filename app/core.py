import sqlite3,csv,io,json
from pathlib import Path
from datetime import datetime,timezone
def now():return datetime.now(timezone.utc).isoformat()
class Platform:
 def __init__(self,path='data/ops.sqlite'):
  if path!=':memory:':Path(path).parent.mkdir(parents=True,exist_ok=True)
  self.db=sqlite3.connect(path,check_same_thread=False);self.db.row_factory=sqlite3.Row;self.db.execute('PRAGMA journal_mode=WAL');self.db.executescript("""CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT,email TEXT UNIQUE,role TEXT);CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY,source TEXT,category TEXT,amount REAL,owner TEXT,created_at TEXT);CREATE TABLE IF NOT EXISTS rules(id INTEGER PRIMARY KEY,name TEXT,condition TEXT,action TEXT,active INTEGER DEFAULT 1);CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY,record_id INTEGER,rule_id INTEGER,status TEXT,message TEXT,created_at TEXT);CREATE TABLE IF NOT EXISTS audit_events(id INTEGER PRIMARY KEY,actor TEXT,action TEXT,entity_type TEXT,entity_id INTEGER,metadata TEXT,created_at TEXT);""");self.db.commit();self.seed()
 def seed(self):
  if self.db.execute('SELECT 1 FROM records').fetchone():return
  self.db.execute('INSERT OR IGNORE INTO users(name,email,role) VALUES (?,?,?)',('Owner','owner@ops.local','owner'));self.db.execute('INSERT INTO records(source,category,amount,owner,created_at) VALUES (?,?,?,?,?)',('seed','revenue',12500,'finance',now()));self.db.execute('INSERT INTO records(source,category,amount,owner,created_at) VALUES (?,?,?,?,?)',('seed','support',4500,'service',now()));self.db.execute('INSERT INTO rules(name,condition,action) VALUES (?,?,?)',('High amount review','amount > 10000','create_alert'));self.db.commit()
 def import_csv(self,text,actor='owner'):
  rows=list(csv.DictReader(io.StringIO(text)));created=0
  self.db.execute('BEGIN IMMEDIATE')
  try:
   for row in rows:
    category=row.get('category','uncategorized').strip();amount=float(row.get('amount','0'));owner=row.get('owner','unknown').strip();cur=self.db.execute('INSERT INTO records(source,category,amount,owner,created_at) VALUES (?,?,?,?,?)',('csv',category,amount,owner,now()));created+=1
    if amount>10000:self.db.execute('INSERT INTO alerts(record_id,rule_id,status,message,created_at) VALUES (?,?,?,?,?)',(cur.lastrowid,1,'open','High amount requires review',now()))
   self.db.execute('INSERT INTO audit_events(actor,action,entity_type,entity_id,metadata,created_at) VALUES (?,?,?,?,?,?)',(actor,'records.imported','record',None,json.dumps({'count':created}),now()));self.db.commit();return {'created':created}
  except Exception:self.db.rollback();raise
 def dashboard(self):
  rows=[dict(r) for r in self.db.execute('SELECT * FROM records ORDER BY id DESC')];summary={}
  for r in rows:summary[r['category']]=round(summary.get(r['category'],0)+r['amount'],2)
  return {'records':rows,'category_totals':summary,'alerts':[dict(r) for r in self.db.execute("SELECT * FROM alerts WHERE status='open' ORDER BY id DESC")],'rules':[dict(r) for r in self.db.execute('SELECT * FROM rules')],'audit':[dict(r) for r in self.db.execute('SELECT * FROM audit_events ORDER BY id DESC LIMIT 50')]}
 def resolve(self,alert_id,actor='owner'):
  row=self.db.execute('SELECT id FROM alerts WHERE id=?',(alert_id,)).fetchone()
  if not row:raise ValueError('alert not found')
  self.db.execute("UPDATE alerts SET status='resolved' WHERE id=?",(alert_id,));self.db.execute('INSERT INTO audit_events(actor,action,entity_type,entity_id,metadata,created_at) VALUES (?,?,?,?,?,?)',(actor,'alert.resolved','alert',alert_id,'{}',now()));self.db.commit();return {'id':alert_id,'status':'resolved'}
