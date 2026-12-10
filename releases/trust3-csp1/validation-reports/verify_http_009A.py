#!/usr/bin/env python3
"""Compare hosted public assets against a trusted local candidate ZIP. Standard library only."""
import argparse, hashlib, json, zipfile, urllib.request, urllib.error, urllib.parse, gzip, re, datetime
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs): return None

def main():
 p=argparse.ArgumentParser();p.add_argument('package');p.add_argument('--origin',required=True);p.add_argument('--output');a=p.parse_args();origin=a.origin.rstrip('/')+'/'
 if origin not in ('https://ajewise.bigxpt.workers.dev/','https://ajewise-cp14-test.bigxpt.workers.dev/'):p.error('Use an authorised AjeWise origin')
 opener=urllib.request.build_opener(NoRedirect());results=[]
 with zipfile.ZipFile(a.package) as z:
  idx=json.loads(z.read('privacy-evidence/verification-index.json')); headers=z.read('_headers').decode(); rows=[(urllib.parse.urlsplit(r['url']).path.lstrip('/'),r['path'],r['media_type']) for r in idx['resources']]+[('index.html', 'index.html','text/html'),('privacy-evidence/index.html','privacy-evidence/index.html','text/html'),('__cp15_missing_probe__.json',None,None)]
  for path,expected,media in rows:
   url=urllib.parse.urljoin(origin,path); row={'url':url,'expected_file':expected,'checks':{}}; c=row['checks']
   try:
    req=urllib.request.Request(url,headers={'User-Agent':'AjeWise-Evidence-Validator/1.0','Accept-Encoding':'identity','Cache-Control':'no-cache'})
    try: response=opener.open(req,timeout=25)
    except urllib.error.HTTPError as exc: response=exc
    aliases={'index.html':'','privacy-evidence/index.html':'privacy-evidence/'}
    if response.code in (301,302,303,307,308):
     location=response.headers.get('Location',''); target=urllib.parse.urljoin(url,location)
     row['redirect']={'status':response.code,'location':location,'target':target}
     response.close()
     c['expected_redirect']=path in aliases and target==urllib.parse.urljoin(origin,aliases[path])
     if not c['expected_redirect']:raise ValueError('unexpected redirect')
     req=urllib.request.Request(target,headers={'User-Agent':'AjeWise-Evidence-Validator/1.1','Accept-Encoding':'identity','Cache-Control':'no-cache'})
     try:response=opener.open(req,timeout=25)
     except urllib.error.HTTPError as exc:response=exc
     row['final_url']=target
    else:row['final_url']=url
    with response as r:
     row['status']=r.code;row['headers']=dict(r.headers.items());body=r.read(16*1024*1024+1)
     if len(body)>16*1024*1024:raise ValueError('response exceeds limit')
     if r.headers.get('Content-Encoding','identity').lower()!='identity':raise ValueError('unexpected content encoding; request identity')
     c['status']=r.code==(200 if expected else 404)
     if expected:
      b=z.read(expected);row['observed_sha256']=hashlib.sha256(body).hexdigest();row['expected_sha256']=hashlib.sha256(b).hexdigest();c['exact_bytes']=body==b
      actual=r.headers.get_content_type();row['media_type']=actual;c['media_type']=actual==media or (media=='application/xml' and actual=='text/xml') or (expected.endswith('.zip') and media=='application/zip' and actual=='application/x-zip-compressed')
      for key,val in [('X-Content-Type-Options','nosniff'),('X-Frame-Options','DENY'),('Referrer-Policy','no-referrer'),('Cache-Control','no-store')]:c[key]=val.lower() in r.headers.get(key,'').lower()
      if expected.endswith('.html'):
       route='/' if expected=='index.html' else '/privacy-evidence/*';policy=re.search(r'^'+re.escape(route)+r'\n  Content-Security-Policy: (.*)$',headers,re.M).group(1);c['CSP']=r.headers.get('Content-Security-Policy')==policy
   except Exception as exc:row['error']=str(exc);c['request_completed']=False
   row['passed']=bool(c) and all(c.values());results.append(row)
 report={'origin':origin,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'package_sha256':hashlib.sha256(open(a.package,'rb').read()).hexdigest(),'passed':sum(r['passed'] for r in results),'total':len(results),'results':results,'scope':'One HTTP client; not proof of AI-platform access or browser runtime privacy.'};s=json.dumps(report,indent=2);print(s)
 if a.output:open(a.output,'w',encoding='utf-8').write(s+'\n')
 return 0 if all(r['passed'] for r in results) else 1
if __name__=='__main__':raise SystemExit(main())
