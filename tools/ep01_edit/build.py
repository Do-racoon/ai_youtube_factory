import subprocess,os,glob,sys,json
from concurrent.futures import ThreadPoolExecutor as T
M="A1=One_contin_4449|A2=One_contin_4451|A3=One_contin_4460|A4=One_contin_4466|A5=Seen_from__4546|A6=First_pers_4488|A7=Third_pers_4504|A8=Third_pers_4488|A9=Third_pers_4515|A10=Third_pers_4501|A11=Third_pers_4507|P11=One_contin_4531|2-1=Close_up_a_4532|2-2=Extreme_cl_4571|2-3=Wide_high__4545|3-1=Medium_wid_4562|3-2=Waist_up_s_4573|3-3=One_contin_4556|4-1=Side_view__4738|4-2=One_contin_4609|4-3=First_pers_4585|4-4=First_pers_4714|4-5=Over_the_s_4738|4-6=Medium_sho_4627|4-7=Over_the_s_4640|4-8=First_pers_4666|4-9=Medium_sho_4656|4-10=First_pers_4675|4-11=One_contin_4657|4-12=Close_up_o_4677|4-13=Medium_sho_4720|4-14=One_contin_4702|4-15=Over_the_s_4694|4-16=Medium_sho_4696|4-17=Knees_up_s_4699|5-1=One_contin_4727|5-2=Close_up_t_4742|5-3=High_diago_4741|5-4=One_contin_4710|5-5=Extreme_wi_4728"
S={}
for p in M.split('|'):
    c,n=p.split('=');S[c]=f'/home/claude/clips_raw/kling_20270101_Creation_{n}_0.mp4';assert os.path.exists(S[c]),c
O=list(S)
if os.path.exists('src/A6b.mp4'): S['A6b']='src/A6b.mp4';O.insert(O.index('A6')+1,'A6b')
CONT={'A2','A3','A4','A6b','A7','A8','A9','A10','A11','P11','2-1','4-2','4-12','4-15','5-1','5-2','5-5'}
TRIM={'3-2':(0,3.8),'2-2':(0,4.5),'4-17':(.3,None)}
def seg(c):
    a,b=TRIM.get(c,(0,None));
    if c in CONT:a=max(a,1/24)
    b=b or 5.0; d=b-a
    o=f'seg/{c}.mp4'; t=f'seg/{c}.tmp.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',S[c],'-vf',f'trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,format=yuv420p','-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.06,afade=t=out:st={d-0.08}:d=0.08','-ac','2','-c:v','libx264','-crf','18','-preset','veryfast','-c:a','aac','-b:a','192k',t],check=True);os.rename(t,o)
if __name__=='__main__':
    with T(4) as e:list(e.map(seg,O))
    open('l.txt','w').write(''.join(f"file 'seg/{c}.mp4'\n" for c in O))
    subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy rough.mp4',shell=True,check=True)
    json.dump(O,open('order.json','w'))
