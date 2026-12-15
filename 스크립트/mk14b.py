import subprocess,re
A='E:/영상/원본/DG14_A_변신.mp4'; Bf='E:/영상/원본/DG14_B_꿈에서깸.mp4'; V='E:/영상/원본/음성/DG14_대사_무슨꿈을꿨냐.mp3'; B2='E:/영상/원본/DG14_B2_꿈이었나.mp4'
B=22.08
C=B+8.0833
subs=[
(0.0,3.6,"말벌이다! 우리 벌들 건드리지 마!","Hornets! Don't touch our bees!"),
(5.5,7.6,"저, 저리 가!","G-go away!"),
(10.0,15.0,"으아아아아!","RAAAAAH!"),
(16.8,21.2,"내 꿀은 아무도 못 건드린다!","Nobody touches my honey!"),
(B+0.0,B+1.8,"썩 꺼져라!","Get lost!"),
(B+5.5,B+7.4,"달곰이 최강!","Dalgom is the strongest!"),
(C+0.6,C+4.4,"어? 꿈이었나?","Huh? Was it a dream?"),
(C+4.7,C+6.9,"달곰아, 무슨 꿈을 꿨냐?","Dalgom, what were you dreaming?"),
(C+7.1,C+10.8,"오늘 한 일, 말벌 물리치기!","Today's job: beating the hornets!"),
(C+11.0,C+12.0,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]trim=0:8.0833,setpts=PTS-STARTPTS,fps=30,scale=720:1280,setsar=1[vb]",
   "[3:v]trim=start=8.0,setpts=PTS-STARTPTS,fps=30,crop=684:1216:0:64,scale=720:1280,setsar=1[vc]",
   "[0:a]aresample=44100[aa]","[1:a]atrim=0:8.0833,asetpts=PTS-STARTPTS,aresample=44100[ab]","[3:a]atrim=start=8.0,asetpts=PTS-STARTPTS,aresample=44100[ac]",
   "[va][aa][vb][ab][vc][ac]concat=n=3:v=1:a=1[v0][am]",
   "[2:a]aresample=44100,volume=1.8,adelay=34860:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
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
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-i',B2,'-/filter_complex','f14.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep14_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1.5,13,19,B+1,B+3,B+6.5,B+7.9,C+0.2,C+2,C+3.5,C+5.5,C+9,C+11.7]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep14_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=13x1",'-frames:v','1','-fps_mode','passthrough','ep14_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep14_final.mp4'],capture_output=True,text=True).stdout)
