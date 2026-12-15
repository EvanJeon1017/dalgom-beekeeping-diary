import subprocess,re,sys
R='E:/영상/원본/영화/'; V=R+'음성/'
clips=[('MV_A_계곡과꿀벌.mp4',22.08),('MV_B_꿀따는날.mp4',30.08),('MV_C_먹구름과함대.mp4',30.08),('MV_D_말벌습격.mp4',30.08),('MV_E_잿빛계곡.mp4',30.08)]
off=[0]
for _,d in clips: off.append(off[-1]+d)
A,B,C,D,E=off[:5]
# (clip offset+start, voice file)
narr=[(A+2.5,'N01_오래된이야기.mp3'),(B+25.3,'N02_그약속을.mp3'),(E+ESN,'N03_꿀벌이사라지면.mp3')] if False else None
ESN=float(sys.argv[1]) if len(sys.argv)>1 else 3.0
narr=[(A+2.5,'N01_오래된이야기.mp3'),(B+25.3,'N02_그약속을.mp3'),(E+ESN,'N03_꿀벌이사라지면.mp3')]
esubs=eval(open('esubs.txt',encoding='utf-8').read()) if len(sys.argv)>2 else []
subs=[
(A+2.5,A+6.2,"꿀벌이 사는 계곡에는 오래된 이야기가 있단다.","In the valley of the honeybees, there is an old story."),
(A+19.3,A+21.8,"꿀냥아, 벌은 친구야!","Kkulnyang, bees are friends!"),
(B+4.0,B+8.0,"우와, 올해 꿀이 제일 많아요!","Wow, the most honey ever this year!"),
(B+15.3,B+17.8,"휴… 꿀냥아!","Phew... Kkulnyang!"),
(B+20.1,B+24.6,"꿀벌들 덕분이야. 내가 꼭 지켜 줄게.","It's all thanks to the bees. I'll protect them."),
(B+25.3,B+29.5,"그 약속을 지켜야 할 날이, 생각보다 빨리 왔단다.","The day to keep that promise came sooner than expected."),
(C+16.4,C+18.4,"벌들이 왜 이러지?","What's wrong with the bees?"),
(C+27.2,C+29.6,"저, 저게 뭐야…","Wh-what is that..."),
(D+14.9,D+17.9,"안 돼! 우리 벌들 내놔!","No! Give back our bees!"),
(E+ESN,E+ESN+4.2,"꿀벌이 사라지면, 꽃도 열매도 사라진단다.","When the bees vanish, so do the flowers and the fruit."),
]+[(E+a,E+b,k,e) for a,b,k,e in esubs]
BS=chr(92)
f=[]
for i in range(5):
    f.append(f"[{i}:v]fps=30,scale=1280:720,setsar=1[v{i}]"); f.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}]")
f.append(''.join(f"[v{i}][a{i}]" for i in range(5))+"concat=n=5:v=1:a=1[v0][am]")
for j,(t,_) in enumerate(narr):
    f.append(f"[{5+j}:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.9,adelay={int(t*1000)}:all=1[n{j}]")
f.append("[am]"+''.join(f"[n{j}]" for j in range(len(narr)))+f"amix=inputs={len(narr)+1}:duration=first:normalize=0,alimiter=limit=0.95[a]")
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(40,int(1050/u))
    open(f'submv/k{i}.txt','w',encoding='utf-8').write(ko); open(f'submv/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='submv/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.83:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='submv/e{i}.txt':fontsize=24:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.83+52:{en_}[s{i}]")
    prev=f's{i}'
open('fmv12.txt','w',encoding='utf-8').write(';\n'.join(f))
cmd=['ffmpeg','-v','error','-y']
for c,_ in clips: cmd+=['-i',R+c]
for _,n in narr: cmd+=['-i',V+n]
cmd+=['-/filter_complex','fmv12.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','mv_act12.mp4']
r=subprocess.run(cmd,capture_output=True,text=True); print(r.stderr[-800:])
sel='+'.join(f'eq(n,{int((a+b)/2*30)})' for a,b,_,_ in subs)
subprocess.run(['ffmpeg','-v','error','-y','-i','mv_act12.mp4','-vf',f"select='{sel}',scale=400:-1,tile=5x3",'-frames:v','1','-fps_mode','passthrough','mv_act12_qa.jpg'])
