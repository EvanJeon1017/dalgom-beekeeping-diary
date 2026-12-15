import re
s=open('mk16.py',encoding='utf-8').read()
head,rest=s.split('subs=[',1); _,tail=rest.split(']\nBS=',1)
head=head.replace('DG16_A_첫출근.mp4','DG17_A_꿀이굳었어요.mp4').replace('DG16_B_목도리.mp4','DG17_B2_다시녹았어요_뚜껑.mp4').replace('DG16_대사_목도리가딱이다.mp3','DG17_대사_추워서굳은거야.mp3')
subs='''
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
'''
tail=tail.replace('sub16','sub17').replace('f16.txt','f17.txt').replace('ep16','ep17').replace('int((B+0.3)*1000)','11000').replace('tile=13x1','tile=16x1')
open('mk17.py','w',encoding='utf-8').write(head+'subs=['+subs+']\nBS='+tail)
