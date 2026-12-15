import subprocess,re
R='E:/영상/원본/영화/'; V=R+'음성/'
clips=[('MV_F_천년벌집전설.mp4',0),('MV_G_길떠남.mp4',0),('MV_H_급류.mp4',0),('MV_I_눈능선과반딧불동굴.mp4',0)]
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
clips=[(c,dur(R+c)) for c,_ in clips]
off=[0]
for _,d in clips: off.append(off[-1]+d)
F,G,H,I=off[:4]
narr=[(F+3.0,'N04_아주먼옛날.mp3'),(F+17.0,'N05_그벌집깊은곳.mp3'),(G+13.5,'V06_조심해서다녀오너라.mp3')]
subs=[
(F+3.0,F+9.7,"아주 먼 옛날, 산꼭대기 천 년 묵은 나무에 첫 번째 꿀벌들이 집을 지었단다.","Long, long ago, the first honeybees built their home in a thousand-year-old tree on the mountaintop."),
(F+17.0,F+22.9,"그 벌집 깊은 곳에는, 지키는 이에게 힘을 주는 금빛 로열젤리가 잠들어 있지.","Deep inside that hive sleeps a golden royal jelly that gives power to those who protect."),
(G+7.8,G+10.8,"꿀냥아, 무서우면 안 가도 돼.","Kkulnyang, you don't have to come if you're scared."),
(G+13.5,G+15.4,"조심해서 다녀오너라.","Travel safely, little one."),
(H+3.0,H+5.5,"건너야 해!","We have to cross!"),
(H+16.3,H+18.3,"꿀냥아, 앞이 안 보여!","Kkulnyang, I can't see!"),
(I+7.4,I+8.9,"조금만 더…!","Just a little more...!"),
(I+23.2,I+28.3,"우와… 별이 땅에 내려왔어.","Wow... the stars came down to the ground."),
]
BS=chr(92); n=len(clips); f=[]
for i in range(n):
    f.append(f"[{i}:v]fps=30,scale=1280:720,setsar=1[v{i}]"); f.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}]")
f.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v0][am]")
for j,(t,_) in enumerate(narr):
    f.append(f"[{n+j}:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.9,adelay={int(t*1000)}:all=1[n{j}]")
f.append("[am]"+''.join(f"[n{j}]" for j in range(len(narr)))+f"amix=inputs={len(narr)+1}:duration=first:normalize=0,alimiter=limit=0.95[a]")
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(40,int(1050/u)); esz=min(24,int(2300/len(en)))
    open(f'submv/k{i}.txt','w',encoding='utf-8').write(ko); open(f'submv/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='submv/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.83:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='submv/e{i}.txt':fontsize={esz}:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.83+52:{en_}[s{i}]")
    prev=f's{i}'
open('fmv34.txt','w',encoding='utf-8').write(';\n'.join(f))
cmd=['ffmpeg','-v','error','-y']
for c,_ in clips: cmd+=['-i',R+c]
for _,nn in narr: cmd+=['-i',V+nn]
cmd+=['-/filter_complex','fmv34.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','mv_act34.mp4']
r=subprocess.run(cmd,capture_output=True,text=True); print(r.stderr[-800:])
sel='+'.join(f'eq(n,{int((a+b)/2*30)})' for a,b,_,_ in subs)
subprocess.run(['ffmpeg','-v','error','-y','-i','mv_act34.mp4','-vf',f"select='{sel}',scale=480:-1,tile=4x2",'-frames:v','1','-fps_mode','passthrough','mv_act34_qa.jpg'])
print(off)
