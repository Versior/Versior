from datetime import date, timedelta


COLORS = ('#414780', '#915392', '#d86499', '#ff99b8', '#fff1d6')

# One 17 × 15 stitch. Overlapping strands tuck under the next row of loops.
STITCH = '''<defs>
  <g id="scarf-stitch">
    <path d="M2 0Q8 1 8.5 7Q10 1 15 0Q17 10 8.5 17Q0 11 2 0Z"/>
    <path d="M2 0Q1 10 8.5 17Q9 9 6 6Q5 12 2 0M15 0Q16 10 8.5 17L9 13Q13 10 15 0" fill="#120f34" opacity=".29"/>
    <path d="M2.5 1Q7 2 7.7 9Q4 6 2.5 1M14.7 .5Q10 2 9.5 10Q13.2 7 14.7 .5" fill="#fff6e9" opacity=".25"/>
    <path d="M3.5 3L5 4M11.5 5L13 3M4 9L6 11M11 11L13 9" stroke="#fff" stroke-linecap="round" opacity=".26"/>
  </g>
</defs>'''

EDGES = '''<defs>
  <g id="scarf-fringe" fill="none" stroke-linecap="round">
    <path d="M48 0C28 4 30 -11 6 2" stroke="currentColor" stroke-width="5"/>
    <path d="M48 -1C28 3 30 -12 6 1" stroke="white" opacity=".45" stroke-width="2.2" stroke-dasharray="1 3"/>
  </g>
  <g id="scarf-loop" fill="none" stroke-linecap="round">
    <path d="M936 -3Q962 -10 957 1Q955 5 937 4" stroke="currentColor" stroke-width="6"/>
    <path d="M937 -4Q957 -9 957 -3" stroke="white" opacity=".4" stroke-width="2" stroke-dasharray="1 3"/>
  </g>
</defs>'''


def scarf(data, mobile=False):
    days = [(date.fromisoformat(day['date']), COLORS[day['level']]) for day in data['contributions']]
    first = days[0][0]
    sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    weeks = (days[-1][0] - sunday).days // 7 + 1
    width = 899 / weeks
    bottom = 198 if mobile else 157
    height = (bottom - 24) / 9
    parts = [STITCH, EDGES, f'''
      <path d="M949 10H957V{bottom + 6}L953 {bottom + 15}L949 {bottom + 6}Z" fill="#d3872b"/>
      <path d="M952 12V{bottom + 6}" stroke="#ffda71" stroke-width="3"/>
      <circle cx="953" cy="10" r="8" fill="#c72f43"/>
      <circle cx="951" cy="8" r="5.5" fill="#fa5757"/>
      <circle cx="949" cy="6" r="2" fill="#ffbe93"/>
      <rect x="47" y="28" width="891" height="{bottom - 32}" fill="#171935"/>
    ''']
    for row in range(9):
        y = 24 + (row + .5) * height
        fringe = COLORS[3 if row % 2 == 0 else 4]
        parts.append(f'<use href="#scarf-fringe" y="{y:.2f}" color="{fringe}"/>')
        parts.append(f'<use href="#scarf-loop" y="{y:.2f}" color="#363c74"/>')

    parts.append(f'<g transform="translate(43 24) scale({width/17:.6f} {height/15:.6f})">')
    ribbing = ('#292d55', '#41437b', '#292d55', '#683962', '#a75475', '#683962')
    for column in range(weeks):
        for y in (0, 120):
            edge = ribbing[column % len(ribbing)]
            parts.append(f'<use href="#scarf-stitch" x="{column*17}" y="{y}" fill="{edge}"/>')

    months = {}
    for day, color in days:
        column, row = divmod((day - sunday).days, 7)
        months.setdefault((day.year, day.month), []).append(column)
        parts.append(f'<use href="#scarf-stitch" x="{column*17}" y="{(row+1)*15}" fill="{color}"/>')
    parts.append('</g>')

    # Ignore short fragments of a month at the edge of a rolling year.
    labels = [(month, cols) for (_, month), cols in months.items() if len(cols) >= 14]
    for month, cols in labels[::2 if mobile else 1]:
        x = 43 + (cols[0] + cols[-1] + 1) * width / 2
        parts.append(f'<text x="{x:.1f}" y="{246 if mobile else 192}" class="muted" '
                     f'font-size="{31 if mobile else 18}" text-anchor="middle">{month}月</text>')
    return ''.join(parts)
