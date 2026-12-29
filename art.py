"""The observer, a little Earth for the dot on the i, and wooden pegs."""


EARTH = '''
<g transform="translate(615 77) rotate(-22)">
  <g class="drift">
    <ellipse rx="41" ry="9" stroke="#f6ac53" stroke-width="4" fill="none"/>
    <circle r="26" fill="#215382"/>
    <circle cx="-1" cy="-2" r="24" fill="#42adcc"/>
    <path fill="#9be4b6" d="M-22 -15Q-15 -26 -1 -26L4 -19L-4 -14L-5 -9L-14 -8L-15 -3L-9 1L-14 3L-22 -5Z
        M-10 3L2 2L11 8L5 13L1 19L-6 21L-6 14L-12 10Z
        M16 -20Q26 -12 25 2L20 10L14 5L13 -3L6 -9L13 -12Z"/>
    <path fill="none" stroke="#eefcd6" stroke-linecap="round" stroke-width="2.5" d="M-16 -12Q-13 -17 -8 -18"/>
    <path fill="none" stroke="#ffca64" stroke-width="4" d="M-41 0C-41 13 41 13 41 0"/>
    <circle r="4" cx="34" cy="5" fill="#ffefb4"/>
  </g>
</g>
<path class="glint" fill="#efaa43" d="M557 73Q557 61 547 59Q557 57 557 45Q559 57 568 59Q558 61 557 73Z"/>
<path class="glint late" fill="#f5736e" d="M663 117Q662 108 655 107Q662 106 663 97Q664 106 671 107Q664 108 663 117Z"/>
'''

OBSERVER = '''
<g stroke="#29243e" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round">
  <path fill="#d54047" d="M-8 -19Q-32 -28 -51 -18L-55 -10L-46 -11L-47 -6Q-34 -15 -10 -12Z"/>
  <path fill="none" stroke="#ff9d7d" d="M-47 -15Q-34 -22 -21 -19"/>
  <g class="peek">
    <path fill="none" d="M14 -55L23 -71"/>
    <circle r="5" cx="24" cy="-71" fill="#ffb54f"/>
    <path fill="#edf4ff" d="M-28 -24C-42 -46 -21 -64 1 -64C22 -64 41 -44 28 -22Q4 -3 -28 -24Z"/>
    <rect x="-36" y="-41" width="9" height="16" rx="4" fill="#74c5cd"/>
    <rect x="27" y="-41" width="9" height="16" rx="4" fill="#74c5cd"/>
    <ellipse rx="27" ry="20" cy="-36" fill="#363b6b"/>
    <path fill="#ffdfb8" d="M-22 -31L-20 -49L-10 -43Q-1 -46 10 -43L20 -49L22 -31C25 -13 -25 -13 -22 -31Z"/>
    <path fill="#f09a56" stroke="none" d="M-18 -46L-18 -38L-12 -42ZM18 -46L18 -38L12 -42ZM-4 -43L0 -36L4 -43Z"/>
    <path class="blink" stroke-width="3.5" d="M-10 -34v3M10 -34v3"/>
    <path fill="none" stroke-width="1.6" d="M-4 -29Q-2 -26 0 -29Q2 -26 4 -29M-1 -30h2"/>
    <path stroke="#f78580" stroke-width="3" d="M-17 -29h3M14 -29h3"/>
    <path fill="#ea4743" d="M-23 -19Q0 -13 23 -19L24 -10Q0 -5 -24 -10Z"/>
  </g>
  <path fill="#c7e3ed" d="M-23 0L-21 -11Q0 -5 21 -11L23 0Z"/>
  <rect x="-26" y="-9" width="17" height="14" rx="7" fill="#ffdfb8"/>
  <rect x="9" y="-9" width="17" height="14" rx="7" fill="#ffdfb8"/>
</g>
<path class="glint" fill="#ffbe50" d="M-47 -41Q-47 -53 -56 -54Q-47 -55 -47 -67Q-46 -55 -38 -54Q-46 -53 -47 -41Z"/>
'''

PEG = '''<defs>
  <g id="peg">
    <path d="M-4 0H4L3 24H-3Z" fill="#c07b37" stroke="#934921" stroke-width="1.5"/>
    <path d="M-3 0H2L1 23H-2Z" fill="#f7b854"/>
    <path d="M-4 9H4V12H-4Z" fill="#aa6236"/>
    <circle cy="10" r="2" fill="#ffe097"/>
  </g>
</defs>'''
