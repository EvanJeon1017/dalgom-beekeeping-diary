import subprocess,re
A='E:/영상/원본/DG18_A_이불덮기.mp4'; Bf='E:/영상/원본/DG18_B_꿀냥이이불.mp4'
V1='E:/영상/원본/음성/DG18_대사_이불덮어주자.mp3'; V2='E:/영상/원본/음성/DG18_대사_꿀냥이이불도.mp3'
B=22.0833
subs=[
(0.2,3.9,"으으, 추워요! 벌들도 춥겠다.","Brr, it's cold! The bees must be cold too."),
(5.0,7.6,"달곰아, 벌들 이불 덮어 주자.","Dalgom, let's tuck the bees in."),
(10.2,12.9,"따뜻하게, 꼼꼼하게…","Nice and warm, nice and snug..."),
(16.6,19.6,"꿀냥아! 그건 벌들 이불이야!","Kkulnyang! That's the bees' blanket!"),
(20.9,22.0,"야옹. (내 건 줄 알았지)","Meow. (Thought it was mine)"),
(B+2.6,B+6.7,"겨울엔 벌들이 공처럼 뭉쳐서 꿀을 먹으며 버텨요.","In winter, bees huddle in a ball and live on honey."),
(B+6.9,B+9.9,"찬 바람이 안 들어가게 이불을 덮어 주는 거예요.","The blanket keeps the cold wind out."),
(B+10.6,B+12.6,"…또 들어갔어요.","...It went back in."),
(B+14.0,B+16.5,"허허, 꿀냥이 이불도 하나 줘야겠다.","Haha, Kkulnyang needs a blanket too."),
(B+16.6,B+17.9,"그르릉… (진작 주지)","Purr... (About time)"),
(B+18.4,B+21.0,"오늘 한 일, 벌통 이불 덮기!","Today's job: tucking in the beehives!"),
(B+21.2,B+22.0,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]",
   "[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   "[2:a]aresample=44100,volume=1.8,adelay=5000:all=1[n1]",
   f"[3:a]aresample=44100,volume=1.8,adelay={int((B+13.2)*1000)}:all=1[n2]",
   "[am][n1][n2]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub18/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub18/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub18/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub18/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f18.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V1,'-i',V2,'-/filter_complex','f18.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep18_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[(a+b)/2 for a,b,_,_ in subs]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep18_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=12x1",'-frames:v','1','-fps_mode','passthrough','ep18_qa.jpg'])
