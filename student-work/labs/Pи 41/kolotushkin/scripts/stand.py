"""Local-only tools for Kolotushkin's isolated PostgreSQL stand. No passwords in output."""
from pathlib import Path
import os,sys,json,subprocess,getpass,time,socket
ROOT=Path(__file__).resolve().parents[1]
PROFILE=json.loads((ROOT/'environment/local_profile.json').read_text(encoding='utf8'))
PG=Path(PROFILE['pg_bin'])
def environment(user='postgres',port=None):
 e=os.environ.copy();password=e.get('PGPASSWORD')
 if not password:
  credentials=Path(PROFILE['credentials_file'])
  password=json.loads(credentials.read_text(encoding='utf8'))[user] if credentials.exists() else getpass.getpass('Local password for '+user+': ')
 e.update(PGHOST=PROFILE['host'],PGPORT=str(port or PROFILE['port']),PGUSER=user,PGPASSWORD=password,PGCLIENTENCODING='UTF8',PGCONNECT_TIMEOUT='5',LANG='C',LC_ALL='C')
 return e

def command(exe,args,e=None):
 r=subprocess.run([str(exe),*map(str,args)],env=e,text=True,capture_output=True,encoding='utf8',errors='replace',creationflags=0x08000000,timeout=240)
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return r.stdout

def sql(q,db='postgres',user='postgres',port=None):
 return command(PG/'psql.exe',['-X','-w','-v','ON_ERROR_STOP=1','-At','-d',db,'-c',q],environment(user,port)).strip()

def assert_own_target():
 assert PROFILE['host']=='127.0.0.1' and PROFILE['port']==55433
 assert Path(sql('SHOW data_directory')).resolve()==Path(PROFILE['pgdata']).resolve(),'Different PGDATA: stopped'
 assert sql('SHOW port')=='55433'

def verify():
 assert_own_target()
 assert sql("SELECT count(*) FROM pg_tables WHERE schemaname='public'",'chinook')=='11'
 assert sql("SELECT count(*) FROM orders",'eshop')=='200000'
 assert sql("SELECT count(*) FROM order_items",'eshop')=='600000'
 assert sql("SELECT count(*) FROM customers",'eshop')=='20000'
 assert sql("SELECT count(*) FROM products",'eshop')=='1000'
 assert sql("SELECT count(*) FROM flyway_schema_history WHERE NOT success",'eshop')=='0'
 assert sql("SELECT indisvalid FROM pg_index WHERE indexrelid='idx_orders_total_amount'::regclass",'eshop')=='t'
 for p in [PROFILE['port'],PROFILE['pool_port']]:
  assert sql("SELECT count(*) FROM orders WHERE status NOT IN('pending','processing')",'eshop','app_backend',p)=='0'
  assert sql("SELECT ssl FROM pg_stat_ssl WHERE pid=pg_backend_pid()",'eshop','app_backend',p)=='t'
 assert sql('SELECT failed_count FROM pg_stat_archiver')=='0'
 assert sql('SET ROLE eshop_manager;SELECT count(*) FROM customers','eshop').splitlines()[-1]=='20000'
 assert sql('SET ROLE eshop_manager;SELECT count(*) FROM orders','eshop').splitlines()[-1]=='200000'
 print('VERIFIED: own PGDATA, Chinook11, eshop counts, history, valid index, RLS, direct/pool backend TLS, archiver0')

def main():
 action=sys.argv[1] if len(sys.argv)>1 else 'status'
 if action=='status':
  print(command(PG/'pg_isready.exe',['-h',PROFILE['host'],'-p',PROFILE['port']]).strip())
  assert_own_target();print('Verified isolated PGDATA; no secrets printed')
 elif action=='verify':verify()
 elif action=='start':
  stand=Path(PROFILE['stand']);assert Path(PROFILE['pgdata']).resolve().parent==stand.resolve()
  try:
   assert_own_target()
  except (RuntimeError,ConnectionError):
   command(PG/'pg_ctl.exe',['-D',PROFILE['pgdata'],'-l',str(stand/'helper_start.log'),'-w','start'])
   assert_own_target()
  with socket.socket() as s:pooled=s.connect_ex((PROFILE['host'],PROFILE['pool_port']))==0
  if not pooled:
   with (stand/'helper_pool_start.log').open('ab') as log:
    subprocess.Popen([PROFILE['pgbouncer_exe'],PROFILE['pgbouncer_config']],stdout=log,stderr=log,creationflags=0x08000000)
   time.sleep(2)
  verify()
 elif action in ['info','validate']:
  assert_own_target();e=environment();e['FLYWAY_PASSWORD']=e['PGPASSWORD']
  r=subprocess.run([PROFILE['flyway'],'-configFiles='+str(ROOT/'flyway.toml'),action],cwd=ROOT,env=e,text=True,capture_output=True,encoding='utf8',errors='replace',creationflags=0x08000000,timeout=90)
  print(r.stdout+r.stderr);raise SystemExit(r.returncode)
 else:raise SystemExit('Actions: status, start, verify, info, validate')
if __name__=='__main__':main()
