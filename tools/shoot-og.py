"""Re-render og-image.png from tools/og-card.html. Run from stonepact-site: python3 tools/shoot-og.py
Checks Windows free RAM >= 4 GB first; temp profile in .tmp (git-excluded)."""
import subprocess,pathlib,shutil,time,sys
from PIL import Image
repo=pathlib.Path(__file__).resolve().parent.parent
CHROME='/mnt/c/Program Files/Google/Chrome/Application/chrome.exe'
PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
win=lambda p:subprocess.check_output(['wslpath','-w',str(p)],text=True).strip()
def ram(): return float(subprocess.check_output([PS,'-NoProfile','-Command','[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)'],text=True).strip())
w=0
while ram()<4:
    if w>=7200: sys.exit('RAM low 2h')
    time.sleep(600);w+=600
prof=repo/'.tmp'/'prof';shutil.rmtree(prof,ignore_errors=True)
raw=repo/'.tmp'/'og-raw.png'
subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--user-data-dir='+win(prof),'--window-size=1200,760','--virtual-time-budget=3000','--screenshot='+win(raw),'file:///'+win(repo/'tools'/'og-card.html').replace('\\','/')],timeout=120,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
shutil.rmtree(prof,ignore_errors=True)
im=Image.open(raw).convert('RGB').crop((0,0,1200,630))
im=im.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
im.save(repo/'og-image.png',optimize=True)
raw.unlink()
print((repo/'og-image.png').stat().st_size)
