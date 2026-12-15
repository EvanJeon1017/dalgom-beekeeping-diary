import subprocess,re
A='E:/영상/원본/DG12_A_로열젤리.mp4'; Bf='E:/영상/원본/DG12_B_맛보기.mp4'; V='E:/영상/원본/음성/DG12_대사_로열젤리란다.mp3'
B=20.06
subs=[
(0.0,3.8,"어? 이건 꿀이 아니네요.","Huh? This isn't honey."),
(4.0,5.5,"하얀 크림 같아요!","It looks like white cream!"),
(6.4,8.7,"그건 로열젤리란다.","That's royal jelly."),
(11.0,15.3,"로열젤리는 여왕벌이 먹는 특별한 밥이에요.","Royal jelly is the special food the queen bee eats."),
(16.0,19.3,"이걸 계속 먹은 아기 벌만 여왕벌이 돼요.","Only a baby bee that keeps eating it becomes a queen."),
(B+0.0,B+2.3,"저도 먹어 볼래요!","I want to try it too!"),
(B+6.0,B+8.3,"으… 시큼해요!","Eek… it's sour!"),
(B+10.0,B+12.0,"달지는 않지만,","It isn't sweet,"),
(B+12.0,B+15.1,"아주 조금밖에 안 나와서 귀한 거래요.","but there's so little of it that it's precious."),
(B+15.2,B+18.4,"오늘 한 일, 로열젤리 맛보기!","Today's job: tasting royal jelly!"),
(B+18.6,B+19.9,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,crop=612:1088:54:192,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]","[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   "[2:a]aresample=44100,volume=1.8,adelay=6400:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub12/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub12/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub12/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub12/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f12.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f12.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep12_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1.5,4.6,5.5,7.5,13,17,B+1,B+7,B+11,B+13,B+17,B+19.2]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep12_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=12x1",'-frames:v','1','-fps_mode','passthrough','ep12_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep12_final.mp4'],capture_output=True,text=True).stdout)
