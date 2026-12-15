import subprocess,re
A='E:/영상/원본/DG14_A_변신.mp4'; Bf='E:/영상/원본/DG14_B_꿈에서깸.mp4'; V='E:/영상/원본/음성/DG14_대사_무슨꿈을꿨냐.mp3'
B=22.08
subs=[
(0.0,3.6,"말벌이다! 우리 벌들 건드리지 마!","Hornets! Don't touch our bees!"),
(5.5,7.6,"저, 저리 가!","G-go away!"),
(10.0,15.0,"으아아아아!","RAAAAAH!"),
(16.8,21.2,"내 꿀은 아무도 못 건드린다!","Nobody touches my honey!"),
(B+0.0,B+1.8,"썩 꺼져라!","Get lost!"),
(B+5.5,B+7.4,"달곰이 최강!","Dalgom is the strongest!"),
(B+9.3,B+11.5,"달곰아, 무슨 꿈을 꿨냐?","Dalgom, what were you dreaming?"),
(B+13.1,B+16.4,"오늘 한 일, 말벌 물리치기!","Today's job: beating the hornets!"),
(B+16.6,B+17.9,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,crop=656:1166:0:114,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]","[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   "[2:a]aresample=44100,volume=1.8,adelay=31380:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub14/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub14/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub14/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub14/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f14.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f14.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep14_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1.5,6.5,12,13,14,19,B+1,B+3,B+6.5,B+9.5,B+10.5,B+14.5,B+17.5]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep14_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=13x1",'-frames:v','1','-fps_mode','passthrough','ep14_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep14_final.mp4'],capture_output=True,text=True).stdout)
