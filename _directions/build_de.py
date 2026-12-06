"""Builds _directions/d/index.html and e/index.html from de.tpl.html (logo, form, mark injected from ../index.html)."""
import re,pathlib
here=pathlib.Path(__file__).parent
src=(here.parent/'index.html').read_text(encoding='utf-8')
lock=re.search(r'<svg viewBox="0 0 545 120" class="lockup".*?</svg>',src,re.S).group(0)
form=re.search(r'<details class="demo" id="demo">.*?</details>',src,re.S).group(0)
mark=re.search(r'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">.*?</svg>',src,re.S).group(0)
# chip: (kind, x%, y px-or-%, w, h, radius, rot, dx, dy, dr, secs, delay, phone-x, phone-y or None)
CH=[
('k1','sq',  '72%','13%', 74,74,'26%', 18, 16,-22, 14, 9,-3,'70%','86%'),
('k2','',    '88%','24%', 120,40,'999px',-38,-14,18,-25, 11,-5,'84%','91%'),
('k1','',    '79%','47%', 150,50,'999px',-32, 20,-14, 20,13,-8,None,None),
('k3','sq',  '64%','16%', 58,58,'28%',-12,-20,12, 24,10,-2,'4%','89%'),
('k4','',    '93%','60%', 70,26,'999px', 20,-10, 16,-16, 9,-6,None,None),
('k2','sq',  '70%','68%', 70,70,'30%', 24, 14,-18, 14,12,-9,None,None),
('k3','',    '86%','76%', 130,44,'999px',-48, 16,-12, 20,15,-4,None,None),
('k1','',    '58%','84%', 96,34,'999px', 14,-8, 22,-18, 8,-11,None,None),
('k4','sq',  '3.5%','14%',46,46,'30%', 18,-30, 10, 18,12,-7,None,None),
('k2','',    '2.5%','78%',74,26,'999px',-28,  8,-10, 15,10,-1,'12%','84%'),
('k1','sq',  '47%','7%',  34,34,'30%', 20, 14,-12, 28,14,-6,None,None),
('k3','',    '96%','8%',  66,24,'999px',-16, 12, 14,-22,10,-3,None,None),
]
def chips():
    o=[]
    for k,sq,x,y,w,h,r,rot,dx,dy,dr,t,d,mx,my in CH:
        cls=k+(' sq' if sq else '')+('' if mx else ' nm')
        st=f'--x:{x};--y:{y};--w:{w}px;--h:{h}px;--r:{r};--rot:{rot}deg;--dx:{dx}px;--dy:{dy}px;--dr:{dr}deg;--t:{t}s;--d:{d}s'
        if mx: st+=f';--mx:{mx};--my:{my}'
        o.append(f'    <i class="{cls}" style="{st}"></i>')
    return '\n'.join(o)
cfg={'d':dict(DIR='D',NAME='"Hearth Light"',T_STUDIO='stone',T_BUSINESS='dark',T_CONTACT='ember'),
     'e':dict(DIR='E',NAME='"Night Shift"',T_STUDIO='dark',T_BUSINESS='stone',T_CONTACT='dark')}
for d,c in cfg.items():
    t=(here/'de.tpl.html').read_text(encoding='utf-8')
    for k,v in c.items(): t=t.replace('{{'+k+'}}',v)
    t=t.replace('{{CHIPS}}',chips()).replace('{{LOCKUP}}',lock).replace('{{FORM}}',form).replace('{{MARK}}',mark)
    (here/d).mkdir(exist_ok=True)
    (here/d/'index.html').write_text(t,encoding='utf-8')
    assert t.count('Book your free demo')==1 and form in t
print('ok')
