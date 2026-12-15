# 영화 「꿀빛 수호자」 3~8막 중간본 만들기 (클립 이어 붙이기 + 내레이션 + 한/영 자막)
# 실행: 작업 폴더에 submv/ 가 있어야 함.  python mkmv_parts.py 34|56|78
import subprocess, re, sys, os
R = 'E:/영상/원본/영화/'; V = R + '음성/'

PARTS = {
 '34': dict(out='mv_act34.mp4', clips=['MV_F_천년벌집전설.mp4', 'MV_G_길떠남.mp4', 'MV_H_급류.mp4', 'MV_I_눈능선과반딧불동굴.mp4', 'MV_J_천년나무와여왕벌.mp4'],
  narr=[(0, 3.0, 'N04_아주먼옛날.mp3'), (0, 17.0, 'N05_그벌집깊은곳.mp3'), (1, 13.5, 'V06_조심해서다녀오너라.mp3'), (4, 1.5, 'N07_늙은여왕벌은.mp3')],
  subs=[
   (0, 3.0, 9.7, "아주 먼 옛날, 산꼭대기 천 년 묵은 나무에 첫 번째 꿀벌들이 집을 지었단다.", "Long, long ago, the first honeybees built their home in a thousand-year-old tree on the mountaintop."),
   (0, 17.0, 22.9, "그 벌집 깊은 곳에는, 지키는 이에게 힘을 주는 금빛 로열젤리가 잠들어 있지.", "Deep inside that hive sleeps a golden royal jelly that gives power to those who protect."),
   (1, 7.8, 10.8, "꿀냥아, 무서우면 안 가도 돼.", "Kkulnyang, you don't have to come if you're scared."),
   (1, 13.5, 15.4, "조심해서 다녀오너라.", "Travel safely, little one."),
   (2, 3.0, 5.5, "건너야 해!", "We have to cross!"),
   (2, 16.3, 18.3, "꿀냥아, 앞이 안 보여!", "Kkulnyang, I can't see!"),
   (3, 7.4, 8.9, "조금만 더…!", "Just a little more...!"),
   (3, 23.2, 28.3, "우와… 별이 땅에 내려왔어.", "Wow... the stars came down to the ground."),
   (4, 1.5, 6.3, "늙은 여왕벌은 물었단다. 힘을 얻으면 무엇을 하겠느냐고.", "The old queen bee asked: what would you do with this power?"),
   (4, 8.5, 13.7, "꿀을 갖고 싶은 게 아니에요. 친구들을 데려오고 싶어요.", "I don't want the honey. I want to bring my friends home."),
  ]),
 '56': dict(out='mv_act56.mp4', clips=['MV_K_각성.mp4', 'MV_L_연습.mp4', 'MV_M_육각형발판.mp4', 'MV_N_꿀창고.mp4', 'MV_O_꼬르륵.mp4'],
  narr=[(0, 14.5, 'N08_지키려는마음.mp3')],
  subs=[
   (0, 6.8, 11.9, "어…? 목소리가 왜 이래?", "Huh...? What happened to my voice?"),
   (0, 14.5, 18.2, "금빛 로열젤리는 지키려는 마음에만 머문단다.", "The golden royal jelly stays only in a heart that wants to protect."),
   (1, 4.7, 6.6, "…살살 한 건데.", "...I barely touched it."),
   (1, 11.5, 12.6, "꿀냥아!", "Kkulnyang!"),
   (1, 15.9, 19.6, "가자, 꿀냥아. 친구들 데리러!", "Let's go, Kkulnyang. Let's bring our friends home!"),
   (2, 11.5, 12.8, "너무 높아!", "It's too high!"),
   (3, 16.2, 18.8, "우리 벌들이야…!", "Those are our bees...!"),
   (4, 8.2, 11.0, "…배가 고파서 그만.", "...I was just so hungry."),
  ]),
 '78': dict(out='mv_act78.mp4', clips=['MV_P_싸움.mp4', 'MV_Q_방패와자물쇠.mp4', 'MV_R_꿀벌합류.mp4', 'MV_S_꿀을나눔.mp4', 'MV_T_귀환.mp4'],
  narr=[(1, 7.7, 'N09_마음이흔들리면.mp3'), (2, 8.0, 'N10_작은벌도모이면.mp3'), (3, 15.5, 'N11_지키는힘은.mp3'), (4, 2.3, 'V12_올해꿀은.mp3'), (4, 12.9, 'N13_꿀벌이사는계곡에는.mp3')],
  subs=[
   (0, 3.6, 5.9, "이번엔 안 날아가요!", "I won't be blown away this time!"),
   (1, 4.5, 7.4, "힘이… 빠진다…", "My strength... is fading..."),
   (1, 7.7, 10.6, "마음이 흔들리면, 빛도 흔들린단다.", "When the heart wavers, the light wavers too."),
   (1, 11.1, 13.5, "꿀냥아! 지금 그럴 때야?!", "Kkulnyang! Is this really the time?!"),
   (2, 4.7, 6.3, "여왕벌님…!", "The queen bees...!"),
   (2, 8.0, 11.2, "작은 벌도 모이면 누구보다 강하단다.", "Even small bees, together, are stronger than anyone."),
   (2, 17.9, 19.0, "같이 가자!", "Let's go together!"),
   (3, 10.0, 13.6, "배고프면 말해요. 꿀은 나눠 먹는 거예요.", "If you're hungry, just say so. Honey is for sharing."),
   (3, 15.5, 18.9, "지키는 힘은, 빼앗는 힘보다 오래간단다.", "The power to protect lasts longer than the power to take."),
   (4, 3.4, 5.8, "올해 꿀은, 나눠 먹자꾸나.", "This year, let's share the honey."),
   (4, 8.3, 12.4, "다녀왔어. …약속, 지켰지?", "I'm back. ...I kept my promise, didn't I?"),
   (4, 12.9, 16.3, "꿀벌이 사는 계곡에는 오래된 이야기가 있단다.", "In the valley where the honeybees live, there is an old story."),
   (4, 16.3, 19.9, "그리고 그 이야기는, 지금도 계속되고 있지.", "And that story is still going on today."),
  ]),
}

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)

def build(key):
    P = PARTS[key]; clips = P['clips']; n = len(clips)
    off = [0]
    for c in clips: off.append(off[-1] + dur(R + c))
    narr = [(off[i] + t, f) for i, t, f in P['narr']]
    subs = [(off[i] + a, off[i] + b, ko, en) for i, a, b, ko, en in P['subs']]
    os.makedirs('submv', exist_ok=True)
    BS = chr(92); f = []
    for i in range(n):
        f.append(f"[{i}:v]fps=30,scale=1280:720,setsar=1[v{i}]"); f.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}]")
    f.append(''.join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v0][am]")
    for j, (t, _) in enumerate(narr):
        f.append(f"[{n+j}:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.9,adelay={int(t*1000)}:all=1[n{j}]")
    f.append("[am]" + ''.join(f"[n{j}]" for j in range(len(narr))) + f"amix=inputs={len(narr)+1}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    prev = 'v0'
    for i, (a, b, ko, en) in enumerate(subs):
        u = 0.95 * len(re.findall('[가-힣]', ko)) + 0.35 * len(re.findall('[^가-힣]', ko))
        sz = min(40, int(1050 / u)); esz = min(24, int(2300 / len(en)))
        open(f'submv/{key}k{i}.txt', 'w', encoding='utf-8').write(ko); open(f'submv/{key}e{i}.txt', 'w', encoding='utf-8').write(en)
        en_ = f"enable='between(t,{a:.2f},{b:.2f})'"
        f.append(f"[{prev}]drawtext=fontfile='C{BS}:/Windows/Fonts/malgunbd.ttf':textfile='submv/{key}k{i}.txt':fontsize={sz}:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.83:{en_}[k{i}]")
        f.append(f"[k{i}]drawtext=fontfile='C{BS}:/Windows/Fonts/arialbd.ttf':textfile='submv/{key}e{i}.txt':fontsize={esz}:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.83+52:{en_}[s{i}]")
        prev = f's{i}'
    open(f'fmv{key}.txt', 'w', encoding='utf-8').write(';\n'.join(f))
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for c in clips: cmd += ['-i', R + c]
    for _, nn in narr: cmd += ['-i', V + nn]
    cmd += ['-/filter_complex', f'fmv{key}.txt', '-map', f'[{prev}]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', P['out']]
    r = subprocess.run(cmd, capture_output=True, text=True); print(r.stderr[-800:])
    sel = '+'.join(f'eq(n,{int((a+b)/2*30)})' for a, b, _, _ in subs)
    rows = (len(subs) + 3) // 4
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', P['out'], '-vf', f"select='{sel}',scale=480:-1,tile=4x{rows}", '-frames:v', '1', '-fps_mode', 'passthrough', P['out'].replace('.mp4', '_qa.jpg')])
    print(key, [round(x, 2) for x in off])

for k in sys.argv[1:]: build(k)
