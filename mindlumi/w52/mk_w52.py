# w52 그림: 칸 비교(원반 대 제2명반 겹침) · 끝자리 표 · 전택궁 열네 별. python3 mk_w52.py
from PIL import Image, ImageDraw, ImageFont
NAVY=(15,23,42);BLUE=(37,99,235);BLUE_L=(219,234,254);GRAY=(100,116,139);GRAY_L=(241,245,249);WHITE=(255,255,255);LINE=(226,232,240)
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';FR='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc';FM='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
def f(p,s): return ImageFont.truetype(p,s,index=1)
CELL={'사':(0,0),'오':(1,0),'미':(2,0),'신':(3,0),'진':(0,1),'유':(3,1),'묘':(0,2),'술':(3,2),'인':(0,3),'축':(1,3),'자':(2,3),'해':(3,3)}
def crop(path,br):
    im=Image.open(path).convert('RGB'); w,h=im.size; c,r=CELL[br]
    return im.crop((round(c*w/4),round(r*h/4),round((c+1)*w/4),round((r+1)*h/4)))
def compare(br,gung,out):
    a=crop('k1-chart-wonban.png',br); b=crop('k1-chart-overlay.png',br)
    W=1600; pw=724; ph=round(a.size[1]*pw/a.size[0]); H=130+ph+130
    img=Image.new('RGB',(W,H),WHITE); d=ImageDraw.Draw(img)
    d.text((52,48),f'원반의 {gung}',font=f(FB,46),fill=NAVY)
    d.text((826,48),f'제2명반을 겹친 {gung}',font=f(FB,46),fill=BLUE)
    img.paste(a.resize((pw,ph),Image.LANCZOS),(52,130)); img.paste(b.resize((pw,ph),Image.LANCZOS),(826,130))
    d.rectangle([50,128,52+pw+2,130+ph+2],outline=(203,213,225),width=3)
    d.rectangle([824,128,826+pw+2,130+ph+2],outline=BLUE,width=3)
    d.text((52,130+ph+36),'표본 명반(지어낸 생년월일시) · [원]은 원반의 별, [제2]는 제2명반의 별',font=f(FR,30),fill=GRAY)
    img.save(out)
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
compare('자','노복궁','k1-4.png')
compare('술','전택궁','m1-3.png')
table('출생연도 끝자리로 찾는 귀인 자리','천괴와 천월은 태어난 해의 천간으로 정해진다 · 음력 설 전 출생은 앞 해로 본다',
 ['출생연도 끝자리','천괴가 앉는 자리','천월이 앉는 자리'],
 [['4 · 8 · 0','축(丑)','미(未)'],['5 · 9','자(子)','신(申)'],['6 · 7','해(亥)','유(酉)'],['1','오(午)','인(寅)'],['2 · 3','묘(卯)','사(巳)']],
 'mindlumi.ai · 그 자리가 내 명반의 무슨 궁인지는 명반에서 확인한다','k1-2.png',hl=4)
R=[['자미','격조 있는 집, 크게 늘어나는 부동산'],['천기','자주 옮겨 다니는 거처'],['태양','밝으면 집안을 일으키는 자리'],['무곡','부동산을 끊임없이 불려 가는 힘'],['천동','갈수록 늘어나는 집'],['염정','스스로 장만해야 하는 불안정한 거처'],['천부','전택궁의 최강자'],['태음','부동산의 별이 제자리에 앉았다'],['탐랑','얻었다 잃기를 반복하는 집'],['거문','말과 다툼이 끊이지 않는 집'],['천상','깨끗하게 정돈된 집'],['천량','대대로 이어진 집을 물려받는다'],['칠살','스스로 개척해야 하는 거처'],['파군','허물고 새로 짓는 집']]
table('전택궁 열네 별 한 줄 풀이','내 전택궁에 앉은 주성을 찾아 그 줄부터 읽는다',['전택궁의 별','한 줄 풀이'],R,
 'mindlumi.ai · 책 「열두 궁으로 읽는 나의 삶」 전택궁 장에서 옮김 · 공궁은 제2명반에서 들어오는 주성으로 읽는다','m1-4.png',colx=(110,420))
