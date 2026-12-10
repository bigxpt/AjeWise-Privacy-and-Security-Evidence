import zipfile,sys,json,re,hashlib,threading,io,csv
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from playwright.sync_api import sync_playwright
import openpyxl
p=Path(sys.argv[1]); z=zipfile.ZipFile(p); app=z.read('index.html'); headers=z.read('_headers').decode(); csp=re.search(r'^/\n  Content-Security-Policy: (.*)$',headers,re.M)[1]; sha=lambda b:hashlib.sha256(b).hexdigest(); results=[]; errors=[]; requests=[]; blocked=[]
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  n=self.path.lstrip('/') or 'index.html'
  if n not in z.namelist(): self.send_error(404);return
  b=z.read(n);self.send_response(200);self.send_header('Content-Type','text/html' if n.endswith('.html') else 'application/zip' if n.endswith('.zip') else 'text/plain');self.send_header('Content-Security-Policy',csp);self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=server.serve_forever,daemon=True).start();origin=f'http://127.0.0.1:{server.server_port}'
def test(name,fn):
 try: v=fn();results.append(dict(name=name,passed=bool(v),detail=v))
 except Exception as e:results.append(dict(name=name,passed=False,error=str(e)))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--no-proxy-server']);ctx=b.new_context(accept_downloads=True,service_workers='block',permissions=['clipboard-read','clipboard-write']);page=ctx.new_page();page.set_default_timeout(4000)
 def route(r):
  if r.request.url.startswith(origin+'/'):r.continue_()
  else:blocked.append(r.request.url);r.abort()
 ctx.route('**/*',route);page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url));
 try:page.goto(origin,wait_until='load')
 except Exception as ex:
  navigation_error=str(ex);page.set_content(app.decode(),wait_until='load')
 else:navigation_error=None
 page.evaluate("switchTab('faq')");page.wait_for_timeout(300)
 test('privacy panel visible',lambda:page.locator('#awTrust').is_visible());test('prompt origin substitution',lambda:page.locator('#awPrompt').input_value()==z.read('privacy-evidence/ai-verification-question.txt').decode().strip().replace('https://ajewise.bigxpt.workers.dev',origin if not navigation_error else 'https://ajewise.bigxpt.workers.dev'))
 def download(sel,expected=None):
  with page.expect_download() as d:page.locator(sel).click()
  data=Path(d.value.path()).read_bytes();return data==expected if expected is not None else bool(data)
 test('prompt download',lambda:download('#awDownloadPrompt',page.locator('#awPrompt').input_value().encode()));test('offline ZIP download',lambda:download('a[href="/privacy-evidence/public-verification-pack.zip"]',z.read('privacy-evidence/public-verification-pack.zip')))
 def clip():
  page.locator('#awCopyPrompt').click();page.wait_for_timeout(200);return page.evaluate('navigator.clipboard.readText()')==page.locator('#awPrompt').input_value()
 test('clipboard',clip)
 def hashfile():
  page.locator('#awExpectedHash').fill(sha(b'fictional'));page.locator('#awHashFile').set_input_files(dict(name='test.txt',mimeType='text/plain',buffer=b'fictional'));page.wait_for_function("document.querySelector('#awHashResult').textContent.includes('Match:')");return True
 test('local fingerprint',hashfile)
 test('CSP blocks fetch',lambda:not navigation_error and page.evaluate("async()=>{try{await fetch('/verify.txt');return false}catch{return true}}"))
 start=len(requests)
 for kind in ['csv','xlsx']:
  for n in [100,1000,5000]:
   rows=[];bal=1000
   for i in range(n):
    d,c=(2,0) if i%2 else (0,5);bal+=c-d;rows.append(['2026-01-01',f'Fictional {i}',d,c,bal,'APP',f'TEST-{i}'])
   if kind=='csv':
    s=io.StringIO();w=csv.writer(s);w.writerow(['Trans Date','Reference','Value Date','Debit','Credit','Balance','Remarks']);w.writerows([[r[0],r[6],r[0],r[2],r[3],r[4],r[1]] for r in rows]);data=s.getvalue().encode()
   else:
    w=openpyxl.Workbook();s=w.active;s.title='Wallet'
    for r in [['Wallet'],['Opening Balance',1000],['Closing Balance',bal],['Total Debit',n//2*2],['Total Credit',(n+1)//2*5],['Trans. Date','Description','Debit','Credit','Balance After','Channel','Transaction Reference']]+rows:s.append(r)
    f=io.BytesIO();w.save(f);data=f.getvalue()
   def parser():
    r=page.evaluate('''async ({bytes,kind})=>{let d=await readAnyStatement(new File([new Uint8Array(bytes)],'fictional.'+kind),{account:'0000000000',name:'Fictional',opening:100000});return [d.records.length,d.walletClose,d.records.reduce((s,r)=>s+r.d,0),d.records.reduce((s,r)=>s+r.c,0)]}''',dict(bytes=list(data),kind=kind));return r==[n,bal*100,n//2*200,(n+1)//2*500]
   test(f'{kind} {n} parser reconciliation',parser)
 test('no parser network requests',lambda:len(requests)==start);test('no page errors',lambda:not errors)
 page.screenshot(path=str(p.parent/'CP15-009_desktop.png'));page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(p.parent/'CP15-009_mobile.png'));test('mobile privacy panel visible',lambda:page.locator('#awTrust').is_visible());version=b.version;b.close()
server.shutdown();out=dict(application_sha256=sha(app),browser=version,navigation_error=navigation_error,scope='Loopback navigation attempted; on failure HTML set_content fallback without HTTP CSP. External requests blocked; direct parser calls not full UI import.',results=results,passed=sum(x['passed'] for x in results),total=len(results),page_errors=errors,requests=requests,blocked=blocked);print(json.dumps(out,indent=2));(p.parent/'CP15-009_browser_results.json').write_text(json.dumps(out,indent=2)+'\n')
