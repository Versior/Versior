"""Regenerate the GitHub profile from the public calendar snapshot."""

import json
from pathlib import Path

from art import EARTH, OBSERVER, PEG
from motifs import MOTIFS
from scarf import COLORS, STITCH, scarf
from yarn import SIGNATURE, TWIST, yarn


GITHUB = 'https://github.com/Versior'
RAW = 'https://raw.githubusercontent.com/Versior/Versior/main'
PROJECTS = [
    ('orbit', 'Orbit', '环听 Orbit', '转动地球，', '听远方的电台。'),
    ('boop', 'Boop', 'Boop', '把文章和照片', '收进自己的博客。'),
    ('aether', 'Aether-Monitor', '以太 Aether', '在地球上看见', '每台服务器的心跳。'),
]

STYLE = '''<style>
  text { font-family: "Songti SC", STSong, "Noto Serif CJK SC", "SimSun", serif; fill: #262538; }
  .muted { fill: #575974; font-family: ui-monospace, Menlo, Consolas, monospace; }
  .heading { font-weight: 900; }
  @media (prefers-color-scheme: dark) {
    text { fill: #f0edf4; }
    .muted { fill: #abaec8; }
  }
  @media (prefers-reduced-motion: no-preference) {
    .drift { animation: float 5s ease-in-out infinite; }
    .glint { animation: pulse 3.2s ease-in-out infinite; }
    .late { animation-delay: -1.6s; }
    .peek { animation: peek 8s ease-in-out infinite; }
    .blink { transform-origin: 0 -32px; animation: blink 5s infinite; }
  }
  @keyframes float { 50% { transform: translateY(-6px) rotate(6deg); } }
  @keyframes pulse { 50% { opacity: .35; } }
  @keyframes peek { 35%, 50% { transform: rotate(7deg); } 76%, 90% { transform: rotate(-5deg); } }
  @keyframes blink { 0%, 80%, 84%, 100% { transform: scaleY(1); } 82% { transform: scaleY(.08); } }
</style>'''


def svg(width, height, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
{STYLE}
{TWIST}
{content}
</svg>
'''


def profile(data, mobile):
    calendar_y = 508 if mobile else 438
    works_y = calendar_y + (303 if mobile else 242)
    end_y = works_y + (105 if mobile else 96)
    bottom = calendar_y + (188 if mobile else 150)
    greeting = ('地球观察员用一根线织了这一页。' if mobile else
                '你好，我是地球观察员。这一页是用一根线织的。')
    tail = yarn([(906, 244), (864, 269, 875, 306, 829, calendar_y - 86),
                 (795, calendar_y - 52), (828, calendar_y - 56),
                 (793, calendar_y - 31), (833, calendar_y - 39),
                 (793, calendar_y - 13), (833, calendar_y - 22),
                 (831, calendar_y + 16, 906, calendar_y - 8, 956, calendar_y + 4),
                 (1008, calendar_y + 15, 979, calendar_y + 37, 943, calendar_y + 34)], .61)
    total = data['total']['lastYear']
    date = data['contributions'][-1]['date'].replace('-', '.')
    stats = f'过去一年 {total} 次' if mobile else f'过去一年 {total} 次贡献  ·  {date}'
    legend = ''.join(f'<use href="#scarf-stitch" x="{20+i*17}" y="-14" fill="{color}"/>'
                     for i, color in enumerate(COLORS))
    thread = yarn([(51, bottom), (28, bottom + 38, 44, works_y - 39, 86, works_y - 35),
                   (143, works_y - 31, 120, works_y - 9, 125, works_y + 10),
                   (131, works_y + 34, 156, works_y + 10, 139, works_y + 10),
                   (123, works_y + 10, 101, works_y + 34, 107, works_y + 16),
                   (113, works_y - 2, 131, works_y + 27, 126, works_y + 45),
                   (120, works_y + 66, 113, end_y - 20, 73, end_y - 26),
                   (27, end_y - 30, 15, end_y - 23, 15, end_y + 3)], .62)
    return svg(1000, end_y, f'''
{yarn(SIGNATURE, 1.1)}
{EARTH}
<text x="436" y="308" font-size="{42 if mobile else 25}" text-anchor="middle">{greeting}</text>
<text x="898" y="305" font-size="{38 if mobile else 29}">别扯。</text>
<text x="30" y="{calendar_y-78}" font-size="{40 if mobile else 28}">一天织一针，折腾越多越亮。</text>
<g transform="translate(30 {calendar_y-36}) scale({1.9 if mobile else 1})">
  <text class="muted" font-size="17">少</text>{legend}
  <text class="muted" x="109" font-size="17">多</text>
  <text class="muted" x="146" font-size="17">{stats}</text>
</g>
<text class="heading" x="836" y="{calendar_y-16}" font-size="77" textLength="143" lengthAdjust="spacingAndGlyphs">扁年</text>
{tail}
<g transform="translate(0 {calendar_y})">{scarf(data, mobile)}</g>
<g transform="translate(686 {calendar_y+24}) scale({1.36 if mobile else 1})">{OBSERVER}</g>
{thread}
<text class="heading" x="20" y="{works_y+48}" font-size="79">成</text>
<text class="heading" x="152" y="{works_y+48}" font-size="79">品</text>
<text x="253" y="{works_y+37}" font-size="{37 if mobile else 25}">挑一件，拆开看看。</text>
<text x="962" y="{works_y+37}" text-anchor="end" class="muted" font-size="{33 if mobile else 19}">全部仓库 ↗</text>''')


def project(key, title, first, second, mobile):
    palette, rows = MOTIFS[key]
    x, y, width = (55, 37, 230) if mobile else (13, 25, 115)
    # Three separate image links meet on the same clothesline.
    if key == 'orbit':
        line = [(15, -3), (15, 28, 80, 10, 177, 15), (251, 19, 311, 14, 347, 14)]
    elif key == 'boop':
        line = [(-8, 14), (95, 14, 114, 21, 197, 15), (276, 10, 318, 14, 347, 14)]
    else:
        line = [(-8, 14), (105, 14, 189, 20, 285, 14), (338, 10, 352, 52, 313, 71)]
    if mobile:
        line = [tuple(n * 1.8 if i % 2 else n for i, n in enumerate(seg)) for seg in line]
    cells = ''.join(f'<use href="#swatch-stitch" x="{col*17}" y="{row*15}" fill="{palette[letter]}"/>'
                    for row, letters in enumerate(rows) for col, letter in enumerate(letters))
    if mobile:
        label = f'<text x="170" y="301" text-anchor="middle" font-size="44" font-weight="700">{title.split()[-1]}</text>'
    else:
        label = f'''<text x="142" y="51" font-size="27" font-weight="700">{title}</text>
<text x="142" y="85" font-size="19">{first}</text>
<text x="142" y="111" font-size="19">{second}</text>'''
    return svg(340, 332 if mobile else 152, f'''
{STITCH}
{PEG}
<defs>
  <g id="swatch-stitch">
    <rect width="17" height="15" opacity=".85"/>
    <use href="#scarf-stitch"/>
  </g>
</defs>
<g transform="translate({x} {y}) scale({width/323:.5f} {width/254:.5f})">
  <rect x="3" y="1" width="317" height="224" rx="4" fill="{palette['.']}"/>
  {cells}
</g>
{yarn(line, .85 if mobile else .62)}
<use href="#peg" transform="translate({x+width*.12:.1f} {y-18}) rotate(-3) scale({1.7 if mobile else 1})"/>
<use href="#peg" transform="translate({x+width*.88:.1f} {y-18}) rotate(3) scale({1.7 if mobile else 1})"/>
{label}''')


def picture(key, link, alt, width):
    return (f'<a href="{link}"><picture>'
            f'<source media="(max-width: 1011px)" srcset="{RAW}/{key}-mobile.svg">'
            f'<img src="{RAW}/{key}.svg" width="{width}" align="top" alt="{alt}">'
            '</picture></a>')


def main():
    data = json.loads(Path('contrib.json').read_text())
    if sum(day['count'] for day in data['contributions']) != data['total']['lastYear']:
        raise ValueError('Contribution counts disagree with the annual total')
    for mobile in (False, True):
        suffix = '-mobile.svg' if mobile else '.svg'
        Path('profile' + suffix).write_text(profile(data, mobile))
        for key, _, title, first, second in PROJECTS:
            Path(key + suffix).write_text(project(key, title, first, second, mobile))

    description = (f"Versior · 地球观察员。一天织一针，过去一年 {data['total']['lastYear']} 次贡献。"
                   '查看全部仓库。')
    panels = [picture('profile', GITHUB + '?tab=repositories', description, '100%')]
    for key, repo, title, first, second in PROJECTS:
        panels.append(picture(key, f'{GITHUB}/{repo}', f'{title} · {first}{second}', '33.33%'))
    # Whitespace between the three links would wrap the last swatch on GitHub.
    Path('README.md').write_text('<!-- Generated by build.py -->\n<p align="center">' + ''.join(panels) + '</p>\n')


if __name__ == '__main__':
    main()
