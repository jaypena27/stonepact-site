"""Reshoot D/E screenshots. Usage: python3 _directions/shoot_de.py   (run from stonepact-site; needs Windows chrome + PIL)
Checks Windows free RAM >= 4 GB before every launch; one instance at a time; temp profile in .tmp (git-excluded)."""
import subprocess,pathlib,shutil,time,sys
from PIL import Image
repo=pathlib.Path(__file__).resolve().parent.parent
OUT=pathlib.Path('/mnt/c/Users/Jaype/BankRun/Logs/for_jay/site')
CHROME='/mnt/c/Program Files/Google/Chrome/Application/chrome.exe'
PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
def win(p): return subprocess.check_output(['wslpath','-w',str(p)],text=True).strip()
def ram():
    return float(subprocess.check_output([PS,'-NoProfile','-Command','[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)'],text=True).strip())
def shoot(url,out,w,h):
    waited=0
    while ram()<4:
        if waited>=7200: sys.exit('RAM low for 2h')
        time.sleep(600);waited+=600
    prof=repo/'.tmp'/'prof'
    shutil.rmtree(prof,ignore_errors=True)
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--user-data-dir='+win(prof),
        f'--window-size={w},{h}','--virtual-time-budget=4000','--screenshot='+win(out),url],timeout=180,check=False,
        stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    shutil.rmtree(prof,ignore_errors=True)
def trim(img,bg_rows_color):
    # crop trailing rows that are page-background (cream) below footer
    px=img.load();w,h=img.size
    y=h-1
    while y>0 and px[w//2,y][:3]==bg_rows_color: y-=1
    return img.crop((0,0,w,min(h,y+1)))
tall=repo/'.tmp'/'tall.png'
for d in 'DE':
    f=repo/'_directions'/d.lower()/'index.html'
    u='file:///'+win(f).replace('\\','/')
    shoot(u,OUT/f'direction_{d}_hero_desktop.png',1440,900)
    shoot(u,tall,1440,9000)
    trim(Image.open(tall).convert('RGB'),(245,241,234)).save(OUT/f'direction_{d}_desktop.png')
    fr=repo/'.tmp'/f'frame_{d}.html'
    fr.write_text(f'<!doctype html><body style="margin:0;background:#808080"><iframe src="{u}" style="border:0;width:390px;height:9000px;display:block"></iframe>')
    shoot('file:///'+win(fr).replace('\\','/'),tall,520,9000)
    im=Image.open(tall).convert('RGB').crop((0,0,390,9000))
    trim(im,(245,241,234)).save(OUT/f'direction_{d}_phone.png')
tall.unlink(missing_ok=True)
print('shot')
