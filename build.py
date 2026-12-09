# 從 ../妹妹2027班表/index.html 產生 GitHub Pages 用的 index.html（加 og 分享標籤）與 cover.jpg
# 換縮圖後把 V 加一，LINE/FB 才會抓新圖
import pathlib, re
from PIL import Image
V = 1
URL = "https://alicebibo.github.io/shift-2027/"
here = pathlib.Path(__file__).parent
src = here.parent / "妹妹2027班表"
html = (src / "index.html").read_text(encoding="utf-8")
html = html.replace('<link rel="artifact-thumbnail" href="thumb.png">\n', "")
html = re.sub(r"<title>.*?</title>", "<title>矽品 2027 班表</title>", html, count=1)
og = f'''<meta name="description" content="2027 做二休二班表：哪天上班、哪天休假，一眼看懂（家人整理版，非官方）">
<meta property="og:type" content="website">
<meta property="og:title" content="矽品 2027 班表">
<meta property="og:description" content="哪天上班、哪天休假，一眼看懂（家人整理版・非官方）">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}cover.jpg?v={V}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
'''
html = html.replace("</title>", "</title>\n" + og, 1)
(here / "index.html").write_text(html, encoding="utf-8")
Image.open(src / "thumb.png").convert("RGB").save(here / "cover.jpg", quality=88)
print("built")
