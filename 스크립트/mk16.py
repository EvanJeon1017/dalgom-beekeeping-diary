import subprocess,re
A='E:/영상/원본/DG16_A_첫출근.mp4'; Bf='E:/영상/원본/DG16_B_목도리.mp4'; V='E:/영상/원본/음성/DG16_대사_목도리가딱이다.mp3'
B=22.0833
subs=[
(1.0,3.7,"꿀냥아, 첫 출근인데 춥지?","Kkulnyang, it's your first day. Cold, huh?"),
(4.3,5.2,"야옹… (얼어 죽겠다)","Meow... (I'm freezing)"),
(6.5,10.7,"벌들은 겨울에 꼭 붙어서 서로 따뜻하게 해 줘요.","In winter, bees huddle close to keep each other warm."),
(11.4,12.7,"우리도 꼭 붙자!","Let's huddle too!"),
(13.4,14.5,"냐악! (숨 막힌다)","Mrow! (Can't breathe)"),
(15.6,18.1,"그럼 이거 입어! 농장 옷이야!","Then wear this! It's the farm uniform!"),
(18.9,20.0,"야옹. (그건 싫다)","Meow. (No thanks)"),
(B+1.5,B+4.9,"달곰아, 고양이한텐 목도리가 딱이다.","Dalgom, a scarf is just right for a cat."),
(B+7.0,B+9.3,"그르릉… (이건 합격)","Purr... (This one passes)"),
(B+9.7,B+13.9,"우와, 꿀벌 무늬다! 이제 진짜 우리 농장 식구야!","Wow, bee stripes! Now you're truly part of our farm family!"),
(B+15.0,B+17.9,"오늘 한 일, 꿀냥이 목도리 매 주기!","Today's job: tying Kkulnyang's scarf!"),
(B+18.7,B+20.0,"…근데 제 건요?","...But where's mine?"),
(B+20.8,B+21.9,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]",
   "[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   f"[2:a]aresample=44100,volume=1.8,adelay={int((B+0.3)*1000)}:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub16/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub16/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub16/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub16/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f16.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f16.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep16_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[(a+b)/2 for a,b,_,_ in subs]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep16_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=13x1",'-frames:v','1','-fps_mode','passthrough','ep16_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep16_final.mp4'],capture_output=True,text=True).stdout)
