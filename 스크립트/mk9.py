import subprocess,re
D=20.06
subs=[
(0.1,4.4,"어? 벌통 문에 노란 틀이 달려 있어요!","Huh? There's a yellow frame on the hive door!"),
(5.2,7.1,"그게 화분틀이란다.","That's a pollen trap."),
(8.1,12.0,"꿀벌은 꽃가루를 뒷다리에 동그랗게 뭉쳐 와요.","Bees pack pollen into little balls on their back legs."),
(12.3,13.9,"이걸 화분이라고 해요.","We call it bee pollen."),
(14.4,16.7,"벌들이 이 좁은 구멍을 지나가면,","When bees squeeze through these tiny holes,"),
(16.8,19.7,"다리에 붙은 화분이 톡 떨어져요.","the pollen pops right off their legs."),
(0.1+D,4.0+D,"우와, 노란 알갱이가 가득해요!","Wow, it's full of yellow grains!"),
(5.0+D,7.45+D,"화분은 아기 벌들의 밥이에요.","Pollen is food for baby bees."),
(7.5+D,10.5+D,"영양이 많아서 사람도 먹어요.","It's so nutritious that people eat it too."),
(10.6+D,13.7+D,"피곤할 때 힘이 나게 도와준대요.","They say it perks you up when you're tired."),
(14.0+D,16.7+D,"오늘 한 일, 화분 모으기!","Today's job: collecting pollen!"),
]
BS=chr(92)
f=[];prev='0:v'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    print(sz,ko)
    open(f'sub9/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub9/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a},{b})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub9/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub9/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
f.append("[1:a]aresample=44100,volume=1.8,adelay=5200:all=1[a1]")
f.append("[0:a][a1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
open('f9.txt','w',encoding='utf-8').write(';\n'.join(f))
r=subprocess.run(['ffmpeg','-v','error','-y','-i','ep9_nocap.mp4','-i','E:/영상/원본/음성/DG9_대사_화분틀이란다.mp3','-/filter_complex','f9.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep9_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[2,6,10,13,15.5,18,22,26,29,32,35.5,37.5]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep9_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=6x2",'-frames:v','1','-fps_mode','passthrough','ep9_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep9_final.mp4'],capture_output=True,text=True).stdout)
