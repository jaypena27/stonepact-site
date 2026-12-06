import re,sys,pathlib
here=pathlib.Path(__file__).parent
src=(here.parent/'index.html').read_text(encoding='utf-8')
lock=re.search(r'<svg viewBox="0 0 545 120" class="lockup".*?</svg>',src,re.S).group(0)
form=re.search(r'<details class="demo" id="demo">.*?</details>',src,re.S).group(0)
mark=re.search(r'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">.*?</svg>',src,re.S).group(0)
for d in 'abc':
    t=(here/f'{d}.tpl.html').read_text(encoding='utf-8')
    t=t.replace('{{LOCKUP}}',lock).replace('{{FORM}}',form).replace('{{MARK}}',mark)
    (here/d/'index.html').write_text(t,encoding='utf-8')
print('ok')
