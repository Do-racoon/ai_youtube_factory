import cv2,numpy as np,subprocess,json,os
E=['-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k']
run=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
# A10: ease the 3.3% scale offset away over 2.5s
if not os.path.exists('seg/A10.orig.mp4'):
    os.rename('seg/A10.mp4','seg/A10.orig.mp4')
W=np.array([[.96744,.00006,22.048],[-.0004,.96745,29.599]],np.float64);I=np.eye(2,3)
v=cv2.VideoCapture('seg/A10.orig.mp4');p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i','seg/A10.orig.mp4','-map','0:v','-map','1:a',*E,'seg/A10.mp4'],stdin=subprocess.PIPE)
i=0
while 1:
    k,f=v.read()
    if not k:break
    t=min(1,i/60);t=t*t*(3-2*t);i+=1
    p.stdin.write((cv2.warpAffine(f,W*(1-t)+I*t,(1080,1920),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP) if t<1 else f).tobytes())
p.stdin.close();p.wait()
# P11: remove double sill
run('-i','/home/claude/clips_raw/kling_20270101_Creation_One_contin_4531_0.mp4','-filter_complex','[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,split[a][b];[a]trim=0.0417:1.95,setpts=PTS-STARTPTS[x];[b]trim=2.95:5,setpts=PTS-STARTPTS[y];[x][y]concat=2:v=1,format=yuv420p[v];[0:a]atrim=0.0417:4.0,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.06,afade=t=out:st=3.87:d=0.08[s]','-map','[v]','-map','[s]','-ac','2','-shortest',*E,'seg/P11.mp4')
O=json.load(open('order.json'))
if os.path.exists('seg/A6b.mp4') and 'A6b' not in O:O.insert(O.index('A6')+1,'A6b');json.dump(O,open('order.json','w'))
os.makedirs('fin',exist_ok=True)
V={'4-6','4-7','4-8','4-9','4-13','4-15','4-16','4-17'}
from concurrent.futures import ThreadPoolExecutor as T
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
if not os.path.exists(FONT): FONT=subprocess.run("fc-list | grep -i 'bold' | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
def fin(c):
    d=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f'seg/{c}.mp4'],capture_output=True,text=True).stdout)
    cut='4.0' if c=='4-17' else None
    if cut:d=4.0
    dt=f"drawtext=fontfile={FONT}:text='{c}':x=36:y=36:fontsize=40:fontcolor=white@0.85:box=1:boxcolor=black@0.45:boxborderw=12"
    a=['-i',f'seg/{c}.mp4','-i','seg/4-12.mp4'] if c in V else ['-i',f'seg/{c}.mp4']
    vol='-6dB' if c=='5-1' else '0dB'
    run(*a,'-t',f'{d:.4f}','-map','0:v','-map','1:a' if c in V else '0:a','-vf',dt,'-af',f'volume={vol},apad',*E,f'fin/{c}.mp4')
with T(4) as e:list(e.map(fin,O))
open('l2.txt','w').write(''.join(f"file 'fin/{c}.mp4'\n" for c in O))
run('-f','concat','-safe','0','-i','l2.txt','-c','copy','-movflags','+faststart','ep01_rough_cut.mp4')
