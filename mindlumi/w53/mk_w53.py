# w53 그림: 올해 흐름 보고서 다섯 칸 표 · 표본 화면 3장(사이트 예시 보기 캡처에 틀만 두름) · 값 표. python3 mk_w53.py
from PIL import Image, ImageDraw, ImageFont
NAVY=(15,23,42);BLUE=(37,99,235);BLUE_L=(219,234,254);GRAY=(100,116,139);GRAY_L=(241,245,249);WHITE=(255,255,255);LINE=(226,232,240)
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';FR='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc';FM='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
def f(p,s): return ImageFont.truetype(p,s,index=1)
def table(title,sub,head,rows,foot,out,colx=(110,520,1010),hl=None):
    W=1600; rh=92; top=300; H=top+70+len(rows)*rh+150
    img=Image.new('RGB',(W,H),WHITE); d=ImageDraw.Draw(img)
    d.text((90,70),'MindLumi · 자미두수 해석',font=f(FM,30),fill=BLUE)
    d.text((90,126),title,font=f(FB,60),fill=NAVY); d.text((90,214),sub,font=f(FR,30),fill=GRAY)
    d.rounded_rectangle([90,top,W-90,top+64],12,fill=NAVY)
    for x,t in zip(colx,head): d.text((x,top+32),t,font=f(FB,30),fill=WHITE,anchor='lm')
    y=top+70
    for i,r in enumerate(rows):
        fill=BLUE_L if (hl is not None and i==hl) else (GRAY_L if i%2==0 else WHITE)
        d.rounded_rectangle([90,y+4,W-90,y+rh-4],12,fill=fill)
        for j,(x,t) in enumerate(zip(colx,r)):
            d.text((x,y+rh/2),t,font=f(FB,40) if j==0 else f(FM,36),fill=NAVY,anchor='lm')
        y+=rh
    d.line([90,y+30,W-90,y+30],fill=LINE,width=2); d.text((90,y+50),foot,font=f(FR,24),fill=GRAY)
    img.save(out)
def screen(srcs,title,out):
    ims=[Image.open('../examples/'+s).convert('RGB') for s in srcs]
    pw=1200; rs=[im.resize((pw,round(im.height*pw/im.width)),Image.LANCZOS) for im in ims]
    H=190+sum(r.height for r in rs)+110; W=1600
    img=Image.new('RGB',(W,H),GRAY_L); d=ImageDraw.Draw(img)
    d.text((90,50),'MindLumi · 올해 흐름 보고서 표본 화면',font=f(FM,30),fill=BLUE)
    d.text((90,96),title,font=f(FB,46),fill=NAVY)
    x=(W-pw)//2; y=180
    d.rounded_rectangle([x-24,y-14,x+pw+24,y+sum(r.height for r in rs)+14],18,fill=WHITE,outline=(203,213,225),width=3)
    for r in rs: img.paste(r,(x,y)); y+=r.height
    d.text((90,y+40),'mindlumi.ai 예시 보기의 표본 보고서 · 실제 사람의 것이 아니며 생년월일시가 없다',font=f(FR,26),fill=GRAY)
    img.save(out)
table('올해 흐름 보고서의 다섯 칸','연도를 2027년으로 고르면 그 한 해를 이 순서로 읽는다',['칸','제목','담기는 것'],
 [['1','올해의 환경 변화','바깥 환경이 움직이는 방향'],['2','올해 나에게 나타나는 변화','그 안에서 나에게 달라지는 것'],['3','긍정적인 흐름','힘을 실어도 되는 쪽'],['4','부정적인 흐름과 실천 가이드','조심할 곳과 할 일 한 줄'],['5','특이사항','영역별 풀이와 그 근거']],
 'mindlumi.ai · 올해 흐름 3,000원 · 내 명반과 내 특성 보기는 무료','p1-1.png',colx=(120,220,880))
screen(['sohan-01.png','sohan-02.png'],'첫 두 칸 - 환경을 먼저, 나를 그다음에','p1-2.png')
screen(['sohan-04.png'],'넷째 칸 - 조심할 흐름마다 실천 한 줄','p1-3.png')
screen(['sohan-05a.png'],'다섯째 칸 - 회색 상자가 근거, 그 아래가 풀이','p1-4.png')
table('보고서 값','내 명반과 내 특성 보기는 무료 · 궁금한 칸만 골라서 본다',['보고서','무엇을 읽나','값'],
 [['올해 흐름','선택한 해 한 해','3,000원'],['10년 흐름','지금 들어와 있는 10년','3,000원'],['인생 전체 흐름','타고난 결과 평생의 큰 그림','5,000원'],['돈과 재물','영역별 · 올해부터 4년의 흐름','3,000원'],['일과 직장','영역별 · 올해부터 4년의 흐름','3,000원'],['사랑과 배우자','영역별 · 올해부터 4년의 흐름','3,000원'],['자녀','영역별 · 올해부터 4년의 흐름','3,000원']],
 'mindlumi.ai · 2026년 12월 기준 사이트 표기 그대로','p1-5.png',colx=(120,560,1300),hl=0)
