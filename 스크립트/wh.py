import sys,whisper
m=whisper.load_model('small')
r=m.transcribe(sys.argv[1],language='ko',word_timestamps=True,fp16=False)
for s in r['segments']:
    print(f"{s['start']:.2f}-{s['end']:.2f} {s['text']}")
    print('   '+' '.join(f"{w['word'].strip()}@{w['start']:.1f}" for w in s['words']))
