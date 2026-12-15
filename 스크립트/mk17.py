import subprocess,re
A='E:/영상/원본/DG17_A_꿀이굳었어요.mp4'; Bf='E:/영상/원본/DG17_B2_다시녹았어요_뚜껑.mp4'; V='E:/영상/원본/음성/DG17_대사_추워서굳은거야.mp3'
B=22.0833
subs=[
(0.4,3.1,"으악! 꿀이 하얗게 변했어요!","Eek! The honey turned white!"),
(3.9,5.9,"꿀냥아, 이거 상한 거야?","Kkulnyang, has it gone bad?"),
(6.2,7.2,"야옹? (나한테 묻지 마)","Meow? (Don't ask me)"),
(7.7,10.2,"안 나와요! 어떡해요!","It won't come out! What do I do!"),
(11.8,14.1,"허허, 상한 게 아니란다.","Haha, it hasn't gone bad."),
(14.2,15.55,"추워서 굳은 거야.","It just hardened in the cold."),
(15.6,17.3,"따뜻한 물에 담가 보렴.","Try soaking it in warm water."),
(19.8,21.6,"야옹. (여긴 내 자리다)","Meow. (This spot is mine)"),
(B+3.2,B+5.8,"꿀 속에는 포도당이 들어 있는데,","Honey has glucose in it,"),
(B+6.2,B+8.0,"추우면 하얗게 굳어요.","and it turns white and hard in the cold."),
(B+8.4,B+9.8,"상한 게 아니에요.","It hasn't gone bad."),
(B+12.6,B+15.0,"우와! 다시 녹았어요!","Wow! It melted again!"),
(B+15.2,B+16.5,"그르릉… (나도 녹는다)","Purr... (I'm melting too)"),
(B+16.9,B+18.9,"오늘 한 일, 꿀 녹이기!","Today's job: melting honey!"),
(B+19.4,B+21.0,"…꿀냥이도 녹았어요.","...Kkulnyang melted too."),
(B+21.3,B+22.0,"헤헤","Hehe"),
]
BS=chr(92)
f=["[0:v]fps=30,scale=720:1280,setsar=1[va]","[1:v]fps=30,scale=720:1280,setsar=1[vb]",
   "[0:a]aresample=44100[aa]","[1:a]aresample=44100[ab]",
   "[va][aa][vb][ab]concat=n=2:v=1:a=1[v0][am]",
   f"[2:a]aresample=44100,volume=1.8,adelay={11000}:all=1[n1]","[am][n1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
prev='v0'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    open(f'sub17/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub17/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub17/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub17/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
open('f17.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',Bf,'-i',V,'-/filter_complex','f17.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep17_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[(a+b)/2 for a,b,_,_ in subs]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep17_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=16x1",'-frames:v','1','-fps_mode','passthrough','ep17_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep17_final.mp4'],capture_output=True,text=True).stdout)
