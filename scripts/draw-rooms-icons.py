#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/rooms (Basic 1 / 6C Rooms and furniture + Prepositions of place). Original artwork.
Run once: python3 scripts/draw-rooms-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'rooms'
OUT.mkdir(parents=True, exist_ok=True)
BG = '<rect width="64" height="64" rx="8" fill="#fff8e1"/>'
def label(t, y=60, size=6, fill='#5d4037'):
    return f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
TABLE = '<rect x="14" y="30" width="36" height="4" fill="#8d6e63"/><rect x="16" y="34" width="3" height="14" fill="#8d6e63"/><rect x="45" y="34" width="3" height="14" fill="#8d6e63"/>'
BALL = lambda x, y: f'<circle cx="{x}" cy="{y}" r="5" fill="#e53935"/>'
CHAIR = '<rect x="44" y="26" width="4" height="22" fill="#5d4037"/><rect x="34" y="38" width="14" height="3" fill="#5d4037"/><rect x="35" y="41" width="3" height="7" fill="#5d4037"/>'
ICONS = {
    'kitchen': BG + '<rect x="8" y="26" width="48" height="20" fill="#bdbdbd"/><rect x="12" y="30" width="12" height="12" fill="#333"/><circle cx="18" cy="36" r="3" fill="#ff7043"/><rect x="30" y="30" width="10" height="4" fill="#4fc3f7"/><rect x="8" y="12" width="48" height="10" fill="#8d6e63"/>' + label('kitchen'),
    'bedroom': BG + '<rect x="10" y="30" width="44" height="14" rx="2" fill="#5c6bc0"/><rect x="12" y="24" width="14" height="8" rx="2" fill="#fff"/><rect x="8" y="44" width="4" height="8" fill="#5d4037"/><rect x="52" y="44" width="4" height="8" fill="#5d4037"/>' + label('bedroom'),
    'bathroom': BG + '<rect x="8" y="34" width="48" height="14" rx="6" fill="#fff" stroke="#90a4ae" stroke-width="2"/><rect x="46" y="12" width="3" height="22" fill="#90a4ae"/><path d="M40 16 h12" stroke="#90a4ae" stroke-width="3"/><path d="M42 20 l-1 4 M45 20 v4 M48 20 l1 4" stroke="#4fc3f7" stroke-width="2"/>' + label('bathroom'),
    'living-room': BG + '<rect x="10" y="28" width="44" height="16" rx="4" fill="#43a047"/><rect x="6" y="24" width="8" height="20" rx="3" fill="#2e7d32"/><rect x="50" y="24" width="8" height="20" rx="3" fill="#2e7d32"/><rect x="26" y="10" width="14" height="10" fill="#333"/>' + label('living room'),
    'office': BG + '<rect x="12" y="30" width="40" height="4" fill="#8d6e63"/><rect x="14" y="34" width="3" height="14" fill="#8d6e63"/><rect x="47" y="34" width="3" height="14" fill="#8d6e63"/><rect x="22" y="16" width="20" height="13" rx="2" fill="#333"/><rect x="24" y="18" width="16" height="9" fill="#4fc3f7"/>' + label('office'),
    'shower': BG + '<rect x="30" y="8" width="4" height="12" fill="#90a4ae"/><rect x="22" y="18" width="20" height="4" rx="2" fill="#90a4ae"/><path d="M26 26 v8 M32 26 v10 M38 26 v8 M29 36 v6 M35 36 v6" stroke="#4fc3f7" stroke-width="2"/>' + label('shower'),
    'toilet': BG + '<rect x="22" y="12" width="20" height="16" rx="2" fill="#fff" stroke="#90a4ae" stroke-width="2"/><ellipse cx="32" cy="36" rx="14" ry="8" fill="#fff" stroke="#90a4ae" stroke-width="2"/><rect x="26" y="42" width="12" height="6" fill="#cfd8dc"/>' + label('toilet'),
    'bathtub': BG + '<path d="M8 28 h48 v10 q0 10 -10 10 h-28 q-10 0 -10 -10z" fill="#fff" stroke="#90a4ae" stroke-width="2"/><rect x="12" y="30" width="40" height="8" fill="#4fc3f7"/><rect x="12" y="14" width="3" height="14" fill="#90a4ae"/>' + label('bathtub'),
    'shelves': BG + '<rect x="12" y="16" width="40" height="3" fill="#8d6e63"/><rect x="12" y="30" width="40" height="3" fill="#8d6e63"/><rect x="12" y="44" width="40" height="3" fill="#8d6e63"/><rect x="16" y="20" width="5" height="10" fill="#e53935"/><rect x="22" y="22" width="5" height="8" fill="#1e88e5"/><rect x="30" y="34" width="5" height="10" fill="#43a047"/><rect x="36" y="36" width="5" height="8" fill="#fdd835"/>' + label('shelves'),
    'closet': BG + '<rect x="14" y="10" width="36" height="40" rx="2" fill="#a1887f"/><rect x="31" y="10" width="2" height="40" fill="#5d4037"/><circle cx="27" cy="30" r="2" fill="#333"/><circle cx="37" cy="30" r="2" fill="#333"/>' + label('closet'),
    'bed': BG + '<rect x="8" y="30" width="48" height="14" rx="2" fill="#e53935"/><rect x="10" y="24" width="14" height="8" rx="2" fill="#fff"/><rect x="8" y="44" width="4" height="8" fill="#5d4037"/><rect x="52" y="44" width="4" height="8" fill="#5d4037"/><rect x="8" y="16" width="4" height="14" fill="#5d4037"/>' + label('bed'),
    'desk': BG + TABLE + '<rect x="20" y="20" width="12" height="9" rx="1" fill="#333"/><rect x="38" y="24" width="8" height="6" fill="#fff" stroke="#999"/>' + label('desk'),
    'chair': BG + '<rect x="24" y="12" width="4" height="36" fill="#5d4037"/><rect x="24" y="12" width="18" height="4" fill="#5d4037"/><rect x="24" y="30" width="18" height="4" fill="#8d6e63"/><rect x="39" y="34" width="4" height="14" fill="#5d4037"/>' + label('chair'),
    'refrigerator': BG + '<rect x="18" y="8" width="28" height="44" rx="3" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/><rect x="18" y="24" width="28" height="2" fill="#90a4ae"/><rect x="40" y="14" width="2" height="7" fill="#90a4ae"/><rect x="40" y="30" width="2" height="10" fill="#90a4ae"/>' + label('refrigerator'),
    'stove': BG + '<rect x="12" y="20" width="40" height="30" rx="2" fill="#bdbdbd"/><rect x="16" y="32" width="32" height="14" fill="#333"/><circle cx="22" cy="24" r="4" fill="#333"/><circle cx="32" cy="24" r="4" fill="#ff7043"/><circle cx="42" cy="24" r="4" fill="#333"/>' + label('stove'),
    'table': BG + TABLE + label('table'),
    'window': BG + '<rect x="14" y="10" width="36" height="40" fill="#4fc3f7" stroke="#8d6e63" stroke-width="3"/><rect x="31" y="10" width="2" height="40" fill="#8d6e63"/><rect x="14" y="29" width="36" height="2" fill="#8d6e63"/><circle cx="24" cy="20" r="4" fill="#ffee58"/>' + label('window'),
    'sofa': BG + '<rect x="10" y="28" width="44" height="16" rx="4" fill="#1e88e5"/><rect x="6" y="24" width="8" height="20" rx="3" fill="#1565c0"/><rect x="50" y="24" width="8" height="20" rx="3" fill="#1565c0"/><rect x="12" y="44" width="4" height="6" fill="#333"/><rect x="48" y="44" width="4" height="6" fill="#333"/>' + label('sofa'),
    'lamp': BG + '<path d="M20 26 L44 26 L38 12 L26 12z" fill="#fdd835"/><rect x="31" y="26" width="2" height="20" fill="#333"/><rect x="24" y="46" width="16" height="4" rx="2" fill="#333"/>' + label('lamp'),
    'on': BG + TABLE + BALL(32, 25) + label('on the table'),
    'in': BG + '<rect x="16" y="22" width="32" height="26" rx="3" fill="#8d6e63"/><rect x="22" y="14" width="20" height="8" rx="2" fill="#5d4037"/>' + BALL(32, 36) + label('in the box'),
    'above': BG + TABLE + '<rect x="18" y="10" width="28" height="3" fill="#5d4037"/><rect x="22" y="13" width="4" height="6" fill="#e53935"/><rect x="28" y="14" width="4" height="5" fill="#1e88e5"/>' + label('above the table'),
    'under': BG + TABLE + BALL(32, 43) + label('under the table'),
    'next-to': BG + TABLE.replace('x="14"', 'x="8"').replace('width="36"', 'width="26"').replace('x="45"', 'x="29"') + CHAIR + label('next to the table'),
    'in-front-of': BG + '<rect x="18" y="12" width="28" height="4" fill="#8d6e63"/><rect x="20" y="16" width="3" height="10" fill="#8d6e63"/><rect x="41" y="16" width="3" height="10" fill="#8d6e63"/><rect x="14" y="30" width="36" height="14" rx="3" fill="#1e88e5"/>' + label('in front of the table'),
    'between': BG + '<rect x="4" y="14" width="14" height="30" fill="#4fc3f7" stroke="#8d6e63" stroke-width="2"/><rect x="46" y="30" width="14" height="4" fill="#8d6e63"/><rect x="48" y="34" width="3" height="12" fill="#8d6e63"/><rect x="26" y="20" width="4" height="26" fill="#5d4037"/><rect x="26" y="34" width="14" height="3" fill="#5d4037"/><rect x="37" y="37" width="3" height="9" fill="#5d4037"/>' + label('between'),
    'behind': BG + '<path d="M28 10 L38 10 L35 20 L31 20z" fill="#fdd835"/><rect x="32" y="20" width="2" height="14" fill="#333"/><rect x="10" y="30" width="44" height="14" rx="4" fill="#43a047"/><rect x="6" y="26" width="8" height="18" rx="3" fill="#2e7d32"/><rect x="50" y="26" width="8" height="18" rx="3" fill="#2e7d32"/>' + label('behind the sofa'),
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
