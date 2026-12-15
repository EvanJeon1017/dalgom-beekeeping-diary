import subprocess,re
D=2.02
subs=[
(0.1,2.2,"어? 큰일 났어요!","Uh-oh! Big trouble!"),
(2.3,4.7,"벌들이 나무에 모여 있어요!","The bees are all gathered on the tree!"),
(4.9,6.7,"허허, 분봉이구나.","Ho ho, they're swarming."),
(6.7,8.7,"새 여왕이 나올 때가 됐나 보다.","A new queen must be on the way."),
(8.8,12.3,"한 벌통에 여왕벌은 딱 한 마리만 살아요.","Only one queen can live in a hive."),
(12.8,14.8,"그래서 새 여왕벌이 태어나면,","So when a new queen is born,"),
(14.9,16.8,"원래 있던 여왕벌은","the old queen"),
(16.9,19.5,"일벌들과 새 집을 찾아 떠나요.","leaves with her workers to find a new home."),
(20.1,21.8,"이걸 분봉이라고 해요.","This is called swarming."),
(21.0+D,23.6+D,"우와, 쏟아진다!","Whoa, they're pouring in!"),
(26.3+D,30.8+D,"이제 여왕벌이 잘 들어갔는지 봐야 해요.","Now we check that the queen went in."),
(31.0+D,34.7+D,"여왕벌이 없으면 벌들이 다시 나가 버리거든요.","Without her, the bees would fly off again."),
(35.2+D,38.2+D,"찾았다! 여왕벌이에요!","Found her! It's the queen!"),
(39.8+D,43.5+D,"일벌들이 입구에서 날개를 붕붕 흔들어요.","Workers fan their wings at the entrance."),
(44.0+D,46.4+D,"여기가 새 집이라고 알려 주는 거예요.","It tells everyone: this is home now."),
(47.7+D,50.0+D,"오늘 한 일, 분봉 받기!","Today's job: catching a swarm!"),
]
BS=chr(92)
f=[];prev='0:v'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    print(sz,ko)
    open(f'sub8r/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub8r/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a},{b})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub8r/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub8r/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
f.append("[1:a]aresample=44100,atempo=1.12,volume=1.8,adelay=4900:all=1[a1]")
f.append("[0:a][a1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
open('f8r3.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i','ep8r3_nocap.mp4','-i','E:/영상/원본/음성/DG8_대사_분봉이구나.mp3','-/filter_complex','f8r3.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep8r3_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1,3.5,5.8,7.7,10,13.5,15.5,18,21,24,30,35,39,43.5,47,51,53.5]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep8r3_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=9x2",'-frames:v','1','-fps_mode','passthrough','ep8r3_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep8r3_final.mp4'],capture_output=True,text=True).stdout)
