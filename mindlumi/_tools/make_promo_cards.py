# 홍보 카드(인스타그램 피드 4:5, 1080x1350) 만들기 - 일요일 홍보 칸용.
# 사용: python3 mindlumi/_tools/make_promo_cards.py book <out_dir>
# ⛔ 올해 흐름을 「달별」 이라고 쓰지 않는다(보고서에 달별 대목이 없다 - 장부 60번).
# 사실은 mindlumi/book/BOOK.md 에 적힌 것만 쓴다(값 19,000원 · 165쪽 · 요약본 21쪽 무료 · 탈잉/크몽).
import sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1350
NAVY, GOLD, WHITE, SOFT = (20, 26, 64), (214, 178, 106), (255, 255, 255), (198, 204, 230)
B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
M = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
def font(p, s): return ImageFont.truetype(p, s, index=1)   # index 1 = KR
def canvas():
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    for y in range(H):   # 위가 조금 밝은 밤하늘
        t = max(0, 1 - y / 700); d.line([(0, y), (W, y)], fill=(int(20 + 18 * t), int(26 + 22 * t), int(64 + 40 * t)))
    return im, d
def center(d, y, text, f, fill):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=fill)
def footer(d, n, total):
    center(d, H - 70, f'MindLumi  ·  {n} / {total}', font(M, 26), SOFT)
def page_slide(src, kicker, title, n, total, out):
    im, d = canvas()
    center(d, 56, kicker, font(M, 30), GOLD); center(d, 104, title, font(B, 50), WHITE)
    pg = Image.open(src).convert('RGB'); box_h = H - 200 - 100
    r = min(box_h / pg.height, (W - 160) / pg.width); pg = pg.resize((int(pg.width * r), int(pg.height * r)), Image.LANCZOS)
    x, y = (W - pg.width) // 2, 200
    d.rounded_rectangle([x - 6, y - 6, x + pg.width + 6, y + pg.height + 6], 14, fill=(255, 255, 255))
    im.paste(pg, (x, y)); footer(d, n, total); im.save(out, quality=92)
def book(out):
    A = '_shorts/assets/mindlumi/book/'; T = 5
    # 1 표지
    im, d = canvas()
    center(d, 70, '사주 명반을 받았는데', font(M, 40), SOFT)
    center(d, 128, '무슨 말인지 모르겠다면', font(B, 62), WHITE)
    cv = Image.open(A + 'cover.jpg').convert('RGB'); r = 900 / cv.height; cv = cv.resize((int(cv.width * r), 900), Image.LANCZOS)
    x = (W - cv.width) // 2; d.rounded_rectangle([x - 5, 255, x + cv.width + 5, 1165], 12, fill=GOLD); im.paste(cv, (x, 260))
    center(d, 1190, '내 명반을 펴 놓고 찾아 읽는 책', font(M, 34), GOLD); footer(d, 1, T); im.save(f'{out}/1.jpg', quality=92)
    page_slide(A + 'how-to-read.jpg', '읽는 법', '세 걸음이면 됩니다', 2, T, f'{out}/2.jpg')
    page_slide(A + 'toc.jpg', '차례', '궁금한 궁부터 펴 봅니다', 3, T, f'{out}/3.jpg')
    page_slide(A + 'card-sample.jpg', '본문 맛보기', '별마다 카드 한 장', 4, T, f'{out}/4.jpg')
    # 5 안내 - 상품명과 값은 항상 보이게
    im, d = canvas()
    center(d, 150, '열두 궁으로 읽는 나의 삶', font(B, 64), WHITE)
    center(d, 240, '자미두수 궁편 · PDF 전자책 165쪽', font(M, 34), SOFT)
    d.rounded_rectangle([110, 360, 970, 640], 28, outline=GOLD, width=3)
    center(d, 400, '요약본 21쪽', font(M, 38), GOLD); center(d, 460, '무료', font(B, 84), WHITE); center(d, 575, 'mindlumi.ai 에서 내려받기', font(M, 32), SOFT)
    d.rounded_rectangle([110, 690, 970, 970], 28, outline=GOLD, width=3)
    center(d, 730, '전체 책', font(M, 38), GOLD); center(d, 790, '19,000원', font(B, 84), WHITE); center(d, 905, '탈잉 · 크몽', font(M, 32), SOFT)
    center(d, 1050, '먼저 내 명반부터 무료로 열어 보세요', font(M, 36), WHITE)
    center(d, 1110, '프로필 링크  mindlumi.ai', font(B, 40), GOLD); footer(d, 5, T); im.save(f'{out}/5.jpg', quality=92)
FACE = '_shorts/assets/mindlumi/face/'
def faces_row(im, d, names, y, size=150):
    """별 캐릭터 얼굴을 금테 동그라미로 한 줄 놓는다."""
    gap = 36; total = len(names) * size + (len(names) - 1) * gap; x = (W - total) // 2
    for nm in names:
        f = Image.open(FACE + nm + '.png').convert('RGB').resize((size, size), Image.LANCZOS)
        m = Image.new('L', (size * 4, size * 4), 0); ImageDraw.Draw(m).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255); m = m.resize((size, size), Image.LANCZOS)
        d.ellipse([x - 5, y - 5, x + size + 5, y + size + 5], fill=GOLD); im.paste(f, (x, y), m)
        w = d.textlength(nm, font=font(M, 26)); d.text((x + (size - w) / 2, y + size + 12), nm, font=font(M, 26), fill=SOFT); x += size + gap
def text_slide(out, n, total, kicker, title, body, faces=None):
    """글 카드 한 장. title · body 는 줄 목록(낱말 중간에서 끊기지 않게 줄을 직접 나눈다). 글 덩어리는 위아래 가운데에 둔다."""
    im, d = canvas()
    h = (80 if kicker else 0) + 104 * len(title) + 110 + sum(34 if t == '' else 70 for t in body)
    bottom = H - 130 - (250 if faces else 0); y = max(90, (bottom - h) // 2 + 20)
    if kicker: center(d, y, kicker, font(M, 36), GOLD); y += 80
    for t in title: center(d, y, t, font(B, 76), WHITE); y += 104
    y += 30; d.line([(W // 2 - 60, y), (W // 2 + 60, y)], fill=GOLD, width=3); y += 80
    for t in body:
        if t == '': y += 34; continue
        center(d, y, t.lstrip('★ '), font(B if t.startswith('★') else M, 42), WHITE if t.startswith('★') else SOFT); y += 70
    if faces: faces_row(im, d, faces, H - 360)
    footer(d, n, total); im.save(f'{out}/{n}.jpg', quality=92)
def rows_slide(out, n, total, kicker, title, rows, note=None):
    """왼쪽 이름 · 오른쪽 값 표 카드. 상품명과 값은 항상 보이게."""
    im, d = canvas(); center(d, 120, kicker, font(M, 34), GOLD); center(d, 180, title, font(B, 60), WHITE); y = 330
    for name, sub, val in rows:
        d.rounded_rectangle([90, y, 990, y + 150], 24, outline=GOLD, width=2)
        d.text((130, y + 28), name, font=font(B, 44), fill=WHITE); d.text((130, y + 92), sub, font=font(M, 28), fill=SOFT)
        w = d.textlength(val, font=font(B, 48)); d.text((950 - w, y + 48), val, font=font(B, 48), fill=GOLD); y += 180
    if note: center(d, y + 20, note, font(M, 34), SOFT)
    center(d, H - 190, '프로필 링크  mindlumi.ai', font(B, 42), GOLD); footer(d, n, total); im.save(f'{out}/{n}.jpg', quality=92)
STEPS = ['① 생년월일과 태어난 시각 입력', '② 내 특성 무료로 확인', '③ 궁금한 칸만 골라 보기']
PRICES = [('올해 흐름', '연도를 골라 그 한 해의 흐름을', '3,000원'), ('10년 흐름', '지금 들어와 있는 10년', '3,000원'),
          ('인생 전체 흐름', '타고난 결과 평생의 큰 그림', '5,000원'), ('돈 · 일 · 사랑 · 자녀', '궁금한 영역만, 올해부터 4년의 흐름', '각 3,000원')]
def sohan2027(out):
    T = 5
    text_slide(out, 1, T, '2027년 정미년', ['새해 운세,', '띠가 아니라', '내 명반에 있습니다'], ['사주를 보는 방법 가운데 하나,', '자미두수로 읽는 2027년'], ['자미', '태양', '무곡', '태음', '천기'])
    text_slide(out, 2, T, '왜 띠로는 부족할까', ['같은 양띠라도', '명반은 다릅니다'], ['태어난 해가 같아도', '달 · 날 · 시각이 다르면', '열두 궁에 앉는 별이 달라집니다', '', '★ 그래서 한 해의 흐름도 사람마다 다릅니다'], ['천동', '염정', '천부', '탐랑', '거문'])
    text_slide(out, 3, T, '올해 흐름 보고서', ['2027년 한 해의', '흐름을 읽어 드립니다'], ['연도를 2027년으로 고르면', '그 해에 들어오는 별과 자리를 풀어 드립니다', '', '★ 왜 그렇게 읽는지 근거를 함께 보여드립니다'], ['천상', '천량', '칠살', '파군', '록존'])
    text_slide(out, 4, T, '보는 순서', ['세 걸음이면 됩니다'], STEPS + ['', '★ 명반과 내 특성은 결제 없이 볼 수 있습니다'])
    rows_slide(out, 5, T, 'mindlumi.ai', '값은 이렇습니다', PRICES, '내 명반 보기는 무료')
def site(out):
    T = 4
    text_slide(out, 1, T, 'MindLumi 마인드루미', ['지금 그 고민,', '내 사주 어디에', '있을까요'], ['생년월일시를 넣으면', '내 명반을 무료로 펴 드립니다'], ['자미', '천부', '태양', '태음', '무곡'])
    text_slide(out, 2, T, '보는 순서', ['세 걸음이면 됩니다'], STEPS + ['', '★ 결제 없이 내 특성부터 확인합니다'])
    text_slide(out, 3, T, 'MindLumi가 읽는 법', ['근거를 함께', '보여드립니다'], ['어느 궁의 어느 별을 보고 읽었는지', '보고서에 같이 적습니다', '', '시기마다 명반을 다시 세워', '그 해의 흐름을 읽습니다'], ['천기', '천량', '문창', '문곡', '좌보'])
    rows_slide(out, 4, T, 'mindlumi.ai', '값은 이렇습니다', PRICES, '내 명반 보기는 무료')
def newyear(out):
    T = 3
    text_slide(out, 1, T, '2027년 정미년', ['새해 복 많이', '받으세요'], ['올 한 해도 평안하시기를 바랍니다', '', 'MindLumi 드림'], ['자미', '천기', '태양', '무곡', '천동'])
    text_slide(out, 2, T, '새해 첫날', ['올해의 나를', '먼저 읽어 보세요'], STEPS + ['', '★ 명반과 내 특성은 무료입니다'])
    rows_slide(out, 3, T, 'mindlumi.ai', '2027년 한 해를 보려면', PRICES[:1] + PRICES[2:3], '연도에서 2027년을 고르면 됩니다')
def list_slide(out, n, total, kicker, title, items):
    """별 이름 - 한 줄 풀이 목록 카드. 문장은 책 표 그대로(BOOK.md)."""
    im, d = canvas(); center(d, 90, kicker, font(M, 34), GOLD); center(d, 150, title, font(B, 58), WHITE); y = 290
    for name, line in items:
        d.rounded_rectangle([70, y, 1010, y + 118], 22, outline=GOLD, width=2)
        try:
            fc = Image.open(f'{FACE}{name}.png').convert('RGB').resize((86, 86), Image.LANCZOS); im.paste(fc, (90, y + 16))
        except Exception: pass
        d.text((196, y + 18), name, font=font(B, 38), fill=GOLD)
        f = font(M, 30 if d.textlength(line, font=font(M, 32)) > 780 else 32); d.text((196, y + 68), line, font=f, fill=WHITE); y += 134
    footer(d, n, total); im.save(f'{out}/{n}.jpg', quality=92)
JAEBAEK = [('자미', '창고가 가득 차는 재물'), ('천기', '머리와 노력으로 버는 돈'), ('태양', '밝은 자리에서는 풍족, 어두운 자리에서는 수고'), ('무곡', '타고난 재물의 별'),
           ('천동', '맨손으로 일구는 늦복'), ('염정', '크게 벌고 크게 잃는 기질'), ('천부', '든든한 재물 창고'), ('태음', '밝으면 창고 가득, 어두우면 흩어진다'),
           ('탐랑', '한꺼번에 큰돈을 만지는 기운'), ('거문', '경쟁 속에서 버는 돈, 무너질 위험도 함께'), ('천상', '모자람 없이 풍족한 재물'), ('천량', '밝으면 상등의 부, 어두우면 하루살이'),
           ('칠살', '움직이며 버는 돈'), ('파군', '자리에 따라 금은보화, 혹은 흩어짐')]
def book_jaebaek(out):
    T = 4
    text_slide(out, 1, T, '책 「열두 궁으로 읽는 나의 삶」', ['내 돈복은', '어느 별에', '있을까요'], ['돈은 명반의 재백궁에서 봅니다', '그 칸에 앉은 별 하나만 찾으면 됩니다'], ['무곡', '천부', '태음', '자미', '탐랑'])
    list_slide(out, 2, T, '재백궁 한눈에 보기 ①', '내 재백궁의 별을 찾아보세요', JAEBAEK[:7])
    list_slide(out, 3, T, '재백궁 한눈에 보기 ②', '내 재백궁의 별을 찾아보세요', JAEBAEK[7:])
    rows_slide(out, 4, T, '책 68~69쪽에서 옮겼습니다', '더 읽으려면', [('내 명반 열기', 'mindlumi.ai 에서 재백궁의 별 확인', '무료'), ('요약본 21쪽', 'mindlumi.ai 에서 내려받기', '무료'), ('전체 책 PDF 165쪽', '탈잉 · 크몽', '19,000원')], '별마다 카드 한 장씩 풀어 둔 책입니다')
if __name__ == '__main__':
    {'book': book, 'sohan2027': sohan2027, 'site': site, 'newyear': newyear, 'book_jaebaek': book_jaebaek}[sys.argv[1]](sys.argv[2])
