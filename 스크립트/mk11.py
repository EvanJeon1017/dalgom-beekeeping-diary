import subprocess,re
A='E:/영상/원본/DG11_A_꽉찬벌통.mp4'; Bf='E:/영상/원본/DG11_B_이층올리기.mp4'; V='E:/영상/원본/음성/DG11_대사_이층을올려주자.mp3'
B=22.08
subs=[
(0.6,2.7,"어? 벌이 엄청 많아졌어요!","Huh? There are so many more bees!"),
(3.9,5.9,"집이 꽉 찼어요!","The hive is packed full!"),
(6.8,9.7,"식구가 늘었으니 이층을 올려 주자.","The family has grown, so let's add a second floor."),
(10.4,14.5,"봄이 되면 벌 식구가 확 늘어나요.","In spring, the bee family grows fast."),
(15.1,18.7,"집이 좁으면 벌들이 이사를 가 버려요.","If the hive gets cramped, the bees move away."),
(19.2,21.9,"그래서 한 층을 더 올려 줘요.","So we add one more floor."),
(B+2.6,B+4.1,"영차, 영차!","Heave-ho, heave-ho!"),
(B+4.2,B+5.8,"조심조심…","Careful, careful…"),
(B+6.8,B+10.1,"아래층은 아기 벌 키우는 방이고,","Downstairs is the nursery for baby bees,"),
(B+10.1,B+13.2,"위층은 꿀 모으는 창고예요.","and upstairs is the honey storeroom."),
(B+15.3,B+18.4,"오늘 한 일, 이층집 올리기!","Today's job: building a second floor!"),
(B+18.6,B+19.8,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]","[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   "[2:a]aresample=44100,volume=1.8,adelay=6800:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub11/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub11/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub11/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub11/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f11.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f11.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep11_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1.5,5,8,12,17,20.5,B+3.3,B+5,B+8,B+12,B+17,B+19.2]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep11_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=12x1",'-frames:v','1','-fps_mode','passthrough','ep11_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep11_final.mp4'],capture_output=True,text=True).stdout)
