# 홍보 카드(인스타그램 피드 4:5, 1080x1350) 만들기 - 일요일 홍보 칸용.
# 사용: python3 mindlumi/_tools/make_promo_cards.py book <out_dir>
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
if __name__ == '__main__':
    {'book': book}[sys.argv[1]](sys.argv[2])
