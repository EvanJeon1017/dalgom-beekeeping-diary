import subprocess,re
B=18.08; C=36.16
subs=[
(0.1,2.9,"어? 벌이 꽃에 앉았어요.","Huh? A bee landed on the flower."),
(3.1,4.9,"온몸이 노래요!","It's yellow all over!"),
(5.6,8.4,"허허, 벌이 일하는 중이란다.","Ho ho, that bee is hard at work."),
(9.5,12.4,"꿀벌은 이 꽃 저 꽃 다니면서","Bees go from flower to flower"),
(12.4,14.5,"꽃가루를 옮겨 줘요.","carrying pollen."),
(15.1,17.4,"그래야 꽃이 열매가 돼요.","That's how flowers turn into fruit."),
(B+1.6,B+5.2,"어? 노란 꽃은 그냥 지나가요!","Huh? It flew right past the yellow one!"),
(B+5.6,B+7.8,"벌은 처음에 꿀을 딴 꽃","A bee sticks to the first kind of flower"),
(B+7.8,B+9.7,"한 가지만 찾아다닌단다.","it took nectar from."),
(B+10.5,B+14.5,"그래서 같은 꽃끼리 꽃가루가 딱 전해져요.","So pollen lands on the same kind of flower."),
(B+14.8,B+17.7,"꿀벌이 이 일을 제일 잘하는 이유예요.","That's why honeybees are the best at this."),
(C+0.8,C+3.2,"이게 다 꿀벌 덕분이란다.","All of this is thanks to the bees."),
(C+3.9,C+6.7,"사과도, 수박도, 호박도","Apples, watermelons, pumpkins —"),
(C+6.8,C+8.7,"꿀벌이 도와줘야 열려요.","they all need the bees' help to grow."),
(C+9.1,C+12.1,"꿀벌이 없으면 먹을 게 확 줄어들어요.","Without bees, we'd have far less to eat."),
(C+12.6,C+15.1,"그래서 꿀벌을 잘 지켜 줘야 해요.","So we have to take good care of them."),
(C+16.1,C+18.2,"꿀벌아, 고마워!","Thank you, bees!"),
(C+18.6,C+21.5,"오늘 한 일, 꿀벌한테 고마워하기!","Today's job: thanking the bees!"),
]
BS=chr(92)
f=[];prev='0:v'
for i,(a,b,ko,en) in enumerate(subs):
    u=0.95*len(re.findall('[가-힣]',ko))+0.35*len(re.findall('[^가-힣]',ko))
    sz=min(44,int(665/u))
    print(sz,ko)
    open(f'sub10/k{i}.txt','w',encoding='utf-8').write(ko)
    open(f'sub10/e{i}.txt','w',encoding='utf-8').write(en)
    en_=f"enable='between(t,{a:.2f},{b:.2f})'"
    f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='sub10/k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.78:{en_}[k{i}]")
    f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='sub10/e{i}.txt':fontsize=26:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.78+62:{en_}[v{i}]")
    prev=f'v{i}'
delays=[5600,int((B+5.6)*1000),int((C+0.8)*1000)]
for j,d in enumerate(delays):
    f.append(f"[{j+1}:a]aresample=44100,volume=1.8,adelay={d}:all=1[a{j+1}]")
f.append("[0:a][a1][a2][a3]amix=inputs=4:duration=first:normalize=0,alimiter=limit=0.95[a]")
open('f10.txt','w',encoding='utf-8').write(';\n'.join(f))
V='E:/영상/원본/음성/'
r=subprocess.run(['ffmpeg','-v','error','-y','-i','ep10_nocap.mp4','-i',V+'DG10_대사_일하는중이란다.mp3','-i',V+'DG10_대사_한가지만.mp3','-i',V+'DG10_대사_꿀벌덕분.mp3','-/filter_complex','f10.txt','-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep10_final.mp4'],capture_output=True,text=True)
print(r.stderr[-800:])
ts=[1.5,4,7,11,13.5,16,B+3,B+6.5,B+8.7,B+12.5,B+16,C+2,C+5,C+7.8,C+10.5,C+14,C+17,C+20]
sel='+'.join(f'eq(n,{int(t*30)})' for t in ts)
subprocess.run(['ffmpeg','-v','error','-y','-i','ep10_final.mp4','-vf',f"select='{sel}',scale=200:-1,tile=9x2",'-frames:v','1','-fps_mode','passthrough','ep10_qa.jpg'])
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','ep10_final.mp4'],capture_output=True,text=True).stdout)
