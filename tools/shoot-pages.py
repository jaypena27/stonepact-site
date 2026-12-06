"""Screenshots before (origin/main) vs after (this branch). Run from stonepact-site: python3 tools/shoot-pages.py [before|after|both] [page ...]
Full-page at phone 390 (iframe trick, headless min window is 500) and desktop 1440. RAM >= 4 GB checked before every launch; temp profile in .tmp (git-excluded)."""
import subprocess,pathlib,shutil,time,sys,re
from PIL import Image
repo=pathlib.Path(__file__).resolve().parent.parent
OUT=pathlib.Path('/mnt/c/Users/Jaype/BankRun/Logs/for_jay/site/final');OUT.mkdir(parents=True,exist_ok=True)
CHROME='/mnt/c/Program Files/Google/Chrome/Application/chrome.exe'
PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
PAGES=['index','gunhold','privacy','terms','404']
win=lambda p:subprocess.check_output(['wslpath','-w',str(p)],text=True).strip()
url=lambda p:'file:///'+win(p).replace('\\','/')
def ram(): return float(subprocess.check_output([PS,'-NoProfile','-Command','[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)'],text=True).strip())
def launch(u,out,w,h):
    waited=0
    while ram()<4:
        if waited>=7200: sys.exit('RAM low for 2h')
        time.sleep(600);waited+=600
    prof=repo/'.tmp'/'prof';shutil.rmtree(prof,ignore_errors=True)
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--user-data-dir='+win(prof),f'--window-size={w},{h}','--virtual-time-budget=5000','--screenshot='+win(out),u],timeout=180,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    shutil.rmtree(prof,ignore_errors=True)
def trim(im):
    px=im.load();w,h=im.size;c=px[w//2,h-1][:3];y=h-1
    while y>0 and px[w//2,y][:3]==c: y-=1
    return im.crop((0,0,w,min(h,y+2)))
def prep(which):
    d=repo/'.tmp'/which;shutil.rmtree(d,ignore_errors=True);d.mkdir(parents=True)
    if which=='before':
        subprocess.run(f'git -C "{repo}" archive origin/main | tar -x -C "{d}"',shell=True,check=True)
    else:
        subprocess.run(f'git -C "{repo}" ls-files -z | xargs -0 -I{{}} cp --parents "{{}}" "{d}"',shell=True,check=True,cwd=repo)
        f=d/'404.html';s=f.read_text();s=s.replace('href="/assets','href="assets').replace('href="/favicon','href="favicon');f.write_text(s)
    return d
which=sys.argv[1] if len(sys.argv)>1 else 'both'
pages=sys.argv[2:] or PAGES
for wh in (['before','after'] if which=='both' else [which]):
    d=prep(wh)
    for p in pages:
        f=d/(p+'.html');tall=repo/'.tmp'/'tall.png'
        launch(url(f),tall,1440,9000);trim(Image.open(tall).convert('RGB')).save(OUT/f'{wh}_{p}_desktop.png')
        fr=repo/'.tmp'/'frame.html';fr.write_text(f'<!doctype html><body style="margin:0;background:#808080"><iframe src="{url(f)}" style="border:0;width:390px;height:9000px;display:block"></iframe>')
        launch(url(fr),tall,520,9000);trim(Image.open(tall).convert('RGB').crop((0,0,390,9000))).save(OUT/f'{wh}_{p}_phone.png')
        tall.unlink(missing_ok=True);print(wh,p,flush=True)
    shutil.rmtree(d,ignore_errors=True)
