import subprocess,re,os
os.makedirs('subday',exist_ok=True)
A='E:/영상/원본/DGday_A2_아침벽돌집.mp4'; Bf='E:/영상/원본/DGday_B_저녁.mp4'
B=20.06
subs=[
(2.0,4.6,"하아암…","Yaaawn…"),
(6.8,9.0,"어푸푸!","Splash, splash!"),
(13.9,15.3,"출근!","Off to work!"),
(17.6,19.8,"안녕, 나비야!","Hi there, butterfly!"),
(B+0.0,B+2.0,"잘 먹겠습니다!","Thank you for the food!"),
(B+15.9,B+19.9,"오늘 한 일… 잘 놀기…","Today's job… playing all day…"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]","[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'subday/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'subday/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='subday/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='subday/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('fday.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-/filter_complex','fday.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','day_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[3,8,14.5,18.5,B+1,B+7,B+12,B+18]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','day_final.mp4','-vf',f"select='{sel}',scale=270:-1,tile=8x1",'-frames:v','1','-fps_mode','passthrough','day_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','day_final.mp4'],capture_output=True,text=True).stdout)
