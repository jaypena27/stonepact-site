"""Builds _directions/d2/index.html from d2.tpl.html (D plus line icons and the How-it-works path). d/ and e/ untouched."""
import re,pathlib
here=pathlib.Path(__file__).parent
src=(here.parent/'index.html').read_text(encoding='utf-8')
lock=re.search(r'<svg viewBox="0 0 545 120" class="lockup".*?</svg>',src,re.S).group(0)
form=re.search(r'<details class="demo" id="demo">.*?</details>',src,re.S).group(0)
mark=re.search(r'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">.*?</svg>',src,re.S).group(0)
ns={}
code=(here/'build_de.py').read_text()
start=code.index('CH=['); end=code.index('cfg=')
exec(code[start:end],ns)
t=(here/'d2.tpl.html').read_text(encoding='utf-8')
for k,v in dict(DIR='D2',NAME='"Hearth Light, revised"',T_STUDIO='stone',T_BUSINESS='dark',T_CONTACT='ember').items(): t=t.replace('{{'+k+'}}',v)
t=t.replace('{{CHIPS}}',ns['chips']()).replace('{{LOCKUP}}',lock).replace('{{FORM}}',form).replace('{{MARK}}',mark)
(here/'d2').mkdir(exist_ok=True)
(here/'d2'/'index.html').write_text(t,encoding='utf-8')
assert t.count('Book your free demo')==1 and form in t
print('ok')
