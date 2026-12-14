"""Restore only into a NEW database on the verified isolated stand. Never DROP."""
import argparse,re,hashlib
from pathlib import Path
from stand import *
p=argparse.ArgumentParser();p.add_argument('database');p.add_argument('--execute',action='store_true');a=p.parse_args()
assert re.fullmatch(r'k_verify_[a-z0-9_]{1,40}',a.database),'Use a new name starting k_verify_'
assert_own_target()
assert sql("SELECT count(*) FROM pg_database WHERE datname='"+a.database+"'")=='0','Receiver exists; nothing changed'
dump=ROOT/'restore/eshop_final.dump';assert dump.is_file()
receipt=json.loads((ROOT/'verification/delivery_restore_receipt.json').read_text(encoding='utf8'))
assert hashlib.sha256(dump.read_bytes()).hexdigest()==receipt['dump_sha256'],'Dump SHA mismatch'
print('Target verified:127.0.0.1:55433/'+a.database+'; dump SHA valid; creates a new database; never deletes an existing database')
if not a.execute:
 print('Review complete. Add --execute to perform this isolated restore.');raise SystemExit(0)
sql('CREATE DATABASE '+a.database)
print(command(PG/'pg_restore.exe',['-w','--exit-on-error','-d',a.database,dump],environment()))
print(command(PG/'psql.exe',['-X','-w','-v','ON_ERROR_STOP=1','-d',a.database,'-f',ROOT/'restore/post_restore_extension_acl.sql'],environment()))
for t in receipt['tables']:
 name=t['table_name'];assert re.fullmatch(r'[a-z_]+',name)
 actual=sql("SELECT count(*)||'|'||coalesce(md5(string_agg(to_jsonb(x)::text,E'\\n' ORDER BY to_jsonb(x)::text)),'NULL') FROM public."+name+' x',a.database)
 expected=str(t['rows'])+'|'+(t['digest'] or 'NULL');assert actual==expected,(name,actual,expected)
for name,expected in receipt['sequence_states'].items():assert sql('SELECT last_value,is_called FROM public.'+name,a.database)==expected
assert sql('SET ROLE eshop_manager;SELECT count(*) FROM customers',a.database).splitlines()[-1]=='20000'
assert sql('SET ROLE eshop_manager;SELECT count(*) FROM orders',a.database).splitlines()[-1]=='200000'
print('RESTORE VERIFIED: all9 table counts and ordered fingerprints, all sequences; extension grants applied')
