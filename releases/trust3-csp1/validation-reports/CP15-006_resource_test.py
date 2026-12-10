import csv,io,json,hashlib,zipfile,sys,threading,platform,re
from pathlib import Path
import psutil,openpyxl
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;base=Path(sys.argv[1]) if len(sys.argv)>1 else D/'AjeWise_CP15-005_Working_Candidate.zip';sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(base) as z: app=z.read('index.html');headers=z.read('_headers').decode()
csp=re.search(r'^/\n  Content-Security-Policy: (.*)$',headers,re.M).group(1)
def fixture(kind,n):
 rows=[];bal=1000
 for i in range(n):
  d,c=(2,0) if i%2 else (0,5);bal+=c-d;rows.append(['2026-01-01',f'Fictional transfer {i}',d,c,bal,'APP',f'TEST-{i}'])
 if kind=='xlsx':
  w=openpyxl.Workbook();s=w.active;s.title='Wallet'
  for r in [['Wallet'],['Opening Balance',1000],['Closing Balance',bal],['Total Debit',sum(r[2] for r in rows)],['Total Credit',sum(r[3] for r in rows)],['Trans. Date','Description','Debit','Credit','Balance After','Channel','Transaction Reference']]+rows:s.append(r)
  b=io.BytesIO();w.save(b);return b.getvalue(),bal
 b=io.StringIO();w=csv.writer(b);w.writerow(['Trans Date','Reference','Value Date','Debit','Credit','Balance','Remarks']);w.writerows([[r[0],r[6],r[0],r[2],r[3],r[4],r[1]] for r in rows]);return b.getvalue().encode(),bal
results=[]
with sync_playwright() as p:
 for kind in ['csv','xlsx']:
  for n in [100,1000,5000]:
   data,bal=fixture(kind,n);browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=browser.new_context(service_workers='block');page=ctx.new_page();blocked=[];errors=[]
   def route(r):
    if r.request.url=='http://localhost:8765/':r.fulfill(status=200,body=app,headers={'Content-Type':'text/html','Content-Security-Policy':csp})
    else:blocked.append(r.request.url);r.abort()
   page.route('**/*',route);page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(app.decode(),wait_until='load');page.wait_for_timeout(300)
   stop=threading.Event();samples=[]
   def sample():
    while not stop.is_set():
     try:samples.append(sum(x.memory_info().rss for x in psutil.Process().children(recursive=True) if x.is_running()))
     except psutil.Error:pass
     stop.wait(.02)
   t=threading.Thread(target=sample);t.start()
   try:
    r=page.evaluate('''async ({bytes,kind})=>{let gaps=[],last=performance.now(),timer=setInterval(()=>{let now=performance.now();gaps.push(now-last);last=now},10);await new Promise(r=>setTimeout(r,30));let start=performance.now();try{let file=new File([new Uint8Array(bytes)],'fictional.'+kind);let d=await readAnyStatement(file,{account:'0000000000',name:'Fictional',opening:100000});let elapsed=performance.now()-start;await new Promise(r=>setTimeout(r,30));return {elapsed_ms:elapsed,max_timer_gap_ms:Math.max(...gaps),rows:d.records.length,closing:d.walletClose,debits:d.records.reduce((s,r)=>s+r.d,0),credits:d.records.reduce((s,r)=>s+r.c,0)}}finally{clearInterval(timer)}}''',{'bytes':list(data),'kind':kind})
   except Exception as ex:r={'error':str(ex)}
   finally:stop.set();t.join()
   r.update(kind=kind,expected_rows=n,expected_closing=bal*100,expected_debits=(n//2)*200,expected_credits=((n+1)//2)*500,fixture_bytes=len(data),fixture_sha256=sha(data),peak_sampled_child_tree_rss_bytes=max(samples,default=0),rss_samples=len(samples),blocked_requests=blocked,page_errors=errors);r['passed']=all(r.get(k)==r['expected_'+k] for k in ['rows','closing','debits','credits']) and not errors;results.append(r);print(kind,n,r,flush=True);version=browser.version;browser.close()
out={'application_sha256':sha(app),'baseline_package_sha256':sha(base.read_bytes()),'browser':version,'platform':platform.platform(),'scope':'HTML loaded with page.set_content after navigation blocked by environment; hosted CSP not applied or tested. Direct readAnyStatement calls in fresh Chromium per case; actual complete CSV/XLSX files, not UI import/commit/render; one run per case; external requests blocked; RSS sums all Python descendant processes including Playwright driver and may double count shared memory; 20ms sampling; timer interval 10ms; not a resource ceiling.','results':results,'passed':sum(r['passed'] for r in results),'total':len(results)}
(D/'CP15-006_resource_results.json').write_text(json.dumps(out,indent=2)+'\n')
