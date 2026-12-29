import json, base64, datetime

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
_f=TTFont('Pacifico.ttf'); _gs=_f.getGlyphSet(); _cmap=_f.getBestCmap(); _hmtx=_f['hmtx']
def text_path(txt, size, cx, baseline):
    scale=size/1000; total=sum(_hmtx[_cmap[ord(ch)]][0] for ch in txt)*scale
    x=cx-total/2; out=[]
    for ch in txt:
        gname=_cmap[ord(ch)]; pen=SVGPathPen(_gs); _gs[gname].draw(pen)
        out.append(f'<path transform="translate({x:.1f},{baseline}) scale({scale:.4f},{-scale:.4f})" d="{pen.getCommands()}"/>')
        x+=_hmtx[gname][0]*scale
    return ''.join(out)
yarn_path=text_path('Versior',190,500,310)
data = json.load(open('contrib.json'))
contribs = data['contributions']
total = data['total']['lastYear']
today = datetime.date.today().isoformat()

W,H = 1000,1500
colors = {0:'#2a2f5e',1:'#7a4a8c',2:'#c25e8e',3:'#e87aa5',4:'#ffd7e6'}
# knitting grid: 53 weeks x 7 days, stitch = V shape
gx, gy, cw, ch = 70, 640, 16.2, 26
stitches=[]
for i,c in enumerate(contribs):
    col,row = divmod(i,7)
    x = gx+col*cw; y = gy+row*ch
    colr = colors[c['level']]
    stitches.append(f'<path d="M{x:.1f},{y:.1f} l5,14 l5,-14" fill="none" stroke="{colr}" stroke-width="4.5" stroke-linecap="round"/>')
grid=''.join(stitches)
months=''.join(f'<text x="{gx+int((m-1)*4.35*cw)}" y="{gy+7*ch+28}" class="small">{m}月</text>' for m in range(1,13))

projects=[
 ("axoxe","自托管个人时间线。\nMarkdown、媒体、RSS。","Go · Vue 3","#e87aa5"),
 ("Orbit 环听","地球就是调频旋钮。\n转动地球听全球电台。","JavaScript","#7ac7e8"),
 ("edgeever","AI 原生个人知识库。\n即时同步，带原生 MCP。","TypeScript","#a5e87a"),
]
cards=[]
for i,(name,desc,lang,colr) in enumerate(projects):
    x=70+i*300; y=1080
    lines=''.join(f'<text x="{x+95}" y="{y+52+j*26}" class="desc">{l}</text>' for j,l in enumerate(desc.split('\n')))
    # knitted swatch
    sw=''.join(f'<path d="M{x+8+ (k%4)*18},{y+18+(k//4)*24} l6,15 l6,-15" fill="none" stroke="{colr}" stroke-width="5" stroke-linecap="round" opacity="{0.45+0.12*(k%5)}"/>' for k in range(16))
    cards.append(f'''
    <g>
      <rect x="{x+30}" y="{y-22}" width="10" height="34" rx="3" fill="#e8b04a"/>
      <rect x="{x+210}" y="{y-22}" width="10" height="34" rx="3" fill="#e8b04a"/>
      {sw}
      <text x="{x+95}" y="{y+24}" class="proj">{name}</text>
      {lines}
      <text x="{x+95}" y="{y+118}" class="lang">{lang}</text>
    </g>''')
cards=''.join(cards)

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>

text{{font-family:'Noto Serif CJK SC','Songti SC',serif;fill:#f2ede6;}}
.yarn{{fill:#d92b2b;stroke:#ff9a8a;stroke-width:2.5;stroke-linecap:round;stroke-dasharray:14 5;animation:flow 3s linear infinite;}}
.yarn2{{fill:none;stroke:#8f1212;stroke-width:3.5;stroke-linecap:round;stroke-dasharray:10 9;stroke-dashoffset:6;animation:flow 3s linear infinite reverse;}}
@keyframes flow{{to{{stroke-dashoffset:-76;}}}}
.sub{{font-size:30px;text-anchor:middle;}}
.mid{{font-size:34px;}}
.small{{font-size:17px;fill:#b9b4ad;}}
.big{{font-size:88px;font-weight:900;}}
.proj{{font-size:32px;font-weight:700;}}
.desc{{font-size:19px;fill:#d8d2c9;}}
.lang{{font-size:18px;fill:#b9b4ad;}}
.thread{{fill:none;stroke:#e33;stroke-width:6;stroke-linecap:round;stroke-dasharray:13 5;animation:flow 2.4s linear infinite;}}
</style>
<rect width="{W}" height="{H}" fill="#0d1117"/>
<path class="thread" d="M-10,300 C150,330 180,250 300,285"/>
<g class="yarn">{yarn_path}</g><g class="yarn2">{yarn_path}</g>
<circle cx="742" cy="150" r="9" fill="#fff"/><circle cx="742" cy="150" r="4" fill="#f4c542"/>
<text class="sub" x="500" y="400">你好，我是地球观察员。这一页是用一根线织的。</text>
<path class="thread" d="M830,330 C900,420 850,500 905,560"/>
<text x="838" y="455" class="mid">别扯。</text>
<text x="70" y="520" class="mid">一天织一针，折腾越多越亮。</text>
<text x="70" y="562" class="small">少 → 多&#160;&#160;过去一年 {total} 次&#160;&#160;·&#160;&#160;{today} 织到这里</text>
<text x="800" y="620" class="big">编年</text>
{grid}
{months}
<path class="thread" d="M70,870 C60,950 180,960 190,1010"/>
<text x="70" y="1005" class="big">成品</text>
<text x="300" y="985" class="mid">织完的几样，晾在一根线上。</text>
<path class="thread" d="M40,1062 C300,1042 700,1042 960,1062"/>
{cards}
<path class="thread" d="M40,1245 C300,1270 700,1270 960,1245"/>
<text class="sub" x="500" y="1335">服务器、AI、开源小工具——线头都在这里。</text>
<text class="small" x="500" y="1390" text-anchor="middle">github.com/Versior · 2021 入驻 · 21 个仓库</text>
</svg>'''
open('profile.svg','w').write(svg)
print('ok', len(svg))

for _name,_y,_h in [('hero.svg',0,450),('chronicle.svg',450,430),('works.svg',880,380),('footer.svg',1260,240)]:
    open(_name,'w').write(svg.replace('width="1000" height="1500" viewBox="0 0 1000 1500"',f'width="1000" height="{_h}" viewBox="0 {_y} 1000 {_h}"'))
