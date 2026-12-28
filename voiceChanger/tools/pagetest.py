import re,json,glob,sys
from playwright.sync_api import sync_playwright
t=open(sys.argv[1]).read(); page=re.search(r'R"HTML\((.*)\)HTML"',t,re.S).group(1)
st=dict(mode=0,volume=30,gain=12,gate=-80,pitch=75,robot=70,level=-28,lost=0); posts=[]
def h(r):
    q=r.request; u=q.url.split('/',3)[3]
    if q.method=='POST':
        posts.append(u)
        if u.startswith('set?'): k,v=u[4:].split('='); st[k]=int(v)
        return r.fulfill(status=204)
    r.fulfill(body=page,content_type='text/html') if u=='' else r.fulfill(body=json.dumps(st),content_type='application/json')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/home/czar/.cache/ms-playwright/chromium_headless_shell-*/*/*headless*shell'))[-1])
    g=b.new_page(viewport=dict(width=390,height=844)); err=[]; g.on('pageerror',lambda e:err.append(str(e))); g.route('**/*',h); g.goto('http://test.local/'); g.wait_for_timeout(600)
    val=lambda k:int(g.input_value('#'+k))
    assert {k:val(k) for k in('volume','gain','gate','pitch','robot')}==dict(volume=30,gain=12,gate=-80,pitch=75,robot=70)
    ids=g.evaluate("[...document.querySelectorAll('[id]')].map(e=>e.id)"); assert len(ids)==len(set(ids)),ids
    for i,n in enumerate(['Mute','Clean','Pitch','Robot']): g.get_by_role('button',name=n,exact=True).click(); g.wait_for_timeout(60); assert posts[-1]==f'set?mode={i}',posts
    for k,v in dict(volume=80,gain=24,gate=-40,pitch=140,robot=120).items(): g.fill('#'+k,str(v)); g.dispatch_event('#'+k,'change'); g.wait_for_timeout(60); assert posts[-1]==f'set?{k}={v}',(k,posts)
    st['mode']=1; g.wait_for_timeout(2300); assert g.locator('button.on').inner_text()=='Clean'   # physical button press shows up
    g.click('#save'); g.wait_for_timeout(200); assert posts[-1]=='save' and 'Saved' in g.inner_text('#msg')
    assert g.evaluate('document.documentElement.scrollWidth')<=390 and not err,err
    g.screenshot(path=sys.argv[2]); print('page test passed',len(posts),'requests')
