import subprocess,re
A='E:/영상/원본/DG15_A_들쥐.mp4'; Bf='E:/영상/원본/DG15_B2_꿀냥이고등어.mp4'; V='E:/영상/원본/음성/DG15_대사_든든한친구.mp3'
B=20.0167
subs=[
(0.0,4.0,"으, 추워… 벌들아, 잘 잤니?","Brr, so cold... Did you sleep well, bees?"),
(5.8,9.3,"으악! 벌집이 다 망가졌어!","Aah! The honeycomb is all ruined!"),
(11.0,12.8,"너, 너 누구야?!","W-who are you?!"),
(13.1,14.6,"찍. (여기 따뜻하네)","Squeak. (It's warm in here)"),
(14.8,16.1,"거기 서!","Stop right there!"),
(16.4,17.8,"으앗!","Whoa!"),
(B+1.2,B+4.0,"어? 고양이다!","Huh? A cat!"),
(B+5.2,B+5.9,"냐앗!","Meow!"),
(B+6.0,B+7.5,"찍! (살려 줘!)","Squeak! (Help!)"),
(B+9.0,B+12.2,"우와… 우리 농장에서 같이 일할래?","Wow... Want to work on our farm?"),
(B+12.4,B+13.3,"야옹. (월급은 멸치로)","Meow. (Pay me in anchovies)"),
(B+13.4,B+16.4,"허허, 든든한 친구가 생겼구나.","Ho ho, you've got a reliable friend now."),
(B+18.0,B+21.1,"오늘 한 일, 친구 사귀기!","Today's job: making a friend!"),
(B+21.2,B+22.0,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]",
   "[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   f"[2:a]aresample=44100,volume=1.8,adelay={int((B+13.4)*1000)}:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub15/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub15/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub15/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub15/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f15.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f15.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep15_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[(a+b)/2 for a,b,_,_ in subs]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep15_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=14x1",'-frames:v','1','-fps_mode','passthrough','ep15_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep15_final.mp4'],capture_output=True,text=True).stdout)
