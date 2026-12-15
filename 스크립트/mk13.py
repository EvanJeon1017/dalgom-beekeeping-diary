import subprocess,re
A='E:/영상/원본/DG13_A_물붓기.mp4'; Bf='E:/영상/원본/DG13_B_물마시는벌.mp4'; V='E:/영상/원본/음성/DG13_대사_물좀떠줘라.mp3'
B=22.08
subs=[
(0.0,3.7,"오늘 너무 더워요!","It's so hot today!"),
(4.7,7.8,"벌들도 목마르다. 물 좀 떠 줘라.","The bees are thirsty too. Get them some water."),
(8.8,11.4,"꿀벌도 물을 마셔요.","Honeybees drink water too."),
(12.0,16.0,"더운 날엔 물을 날라서 벌통을 시원하게 해요.","On hot days they carry water to cool the hive."),
(18.1,21.4,"돌을 넣어 줘야 벌이 물에 안 빠져요.","Put stones in so the bees don't fall in."),
(B+0.0,B+2.7,"천천히 마셔.","Drink slowly."),
(B+3.0,B+4.3,"많이 있어!","There's plenty!"),
(B+5.9,B+10.9,"벌들은 물 있는 곳을 한번 알면 계속 찾아와요.","Once bees find water, they keep coming back."),
(B+12.3,B+15.0,"오늘 한 일, 벌 물 주기!","Today's job: giving the bees water!"),
(B+16.0,B+17.6,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,crop=656:1166:32:114,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]","[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   "[2:a]aresample=44100,volume=1.8,adelay=4700:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub13/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub13/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub13/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub13/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f13.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f13.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep13_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1.5,5,6,10,14,20,B+1,B+3.5,B+8,B+13.5,B+16.5,B+17.5]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep13_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=12x1",'-frames:v','1','-fps_mode','passthrough','ep13_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep13_final.mp4'],capture_output=True,text=True).stdout)
