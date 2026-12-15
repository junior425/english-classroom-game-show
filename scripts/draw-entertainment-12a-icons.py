#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/entertainment-12a (Basic 2 / 12A Entertainment + Present perfect ever/never). Original artwork.
Run once: python3 scripts/draw-entertainment-12a-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'entertainment-12a'
OUT.mkdir(parents=True, exist_ok=True)

BG = '<rect width="64" height="64" rx="8" fill="#ede7f6"/>'
STAGE = '<rect width="64" height="64" rx="8" fill="#1a1a2e"/><rect x="0" y="46" width="64" height="18" fill="#5d4037"/><path d="M0 0 h12 q-4 22 0 46 h-12z M64 0 h-12 q4 22 0 46 h12z" fill="#b71c1c"/>'
TXT = lambda t, y=59, size=6.5, fill='#1e293b': f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
PERSON = lambda x, y, fill: f'<circle cx="{x}" cy="{y}" r="5" fill="{fill}"/><path d="M{x-6} {y+18} v-9 q0 -5 6 -5 q6 0 6 5 v9z" fill="{fill}"/>'

ICONS = {
    # 6 People
    'actor': BG
        + '<path d="M12 16 q10 -4 20 0 v16 q-10 10 -20 0z" fill="#ffd54f" stroke="#f57f17" stroke-width="1.5"/>'
        + '<circle cx="18" cy="23" r="1.5" fill="#333"/><circle cx="26" cy="23" r="1.5" fill="#333"/><path d="M17 29 q5 4 10 0" stroke="#333" stroke-width="1.5" fill="none"/>'
        + '<path d="M32 24 q10 -4 20 0 v16 q-10 10 -20 0z" fill="#90caf9" stroke="#1565c0" stroke-width="1.5"/>'
        + '<circle cx="38" cy="31" r="1.5" fill="#333"/><circle cx="46" cy="31" r="1.5" fill="#333"/><path d="M37 39 q5 -4 10 0" stroke="#333" stroke-width="1.5" fill="none"/>',
    'artist': BG
        + '<path d="M20 54 l8 -38 M44 54 l-8 -38 M16 42 h32" stroke="#8d6e63" stroke-width="3"/>'
        + '<rect x="18" y="14" width="28" height="24" rx="2" fill="#fafafa" stroke="#5d4037" stroke-width="2"/>'
        + '<circle cx="26" cy="22" r="4" fill="#ef5350"/><path d="M22 34 l8 -9 l6 6 l4 -4 l4 7z" fill="#42a5f5"/>'
        + '<circle cx="46" cy="46" r="8" fill="#ffcc80" stroke="#e65100"/><circle cx="43" cy="43" r="2" fill="#e53935"/><circle cx="49" cy="43" r="2" fill="#1e88e5"/><circle cx="46" cy="49" r="2" fill="#43a047"/>',
    'dancer': BG
        + '<circle cx="32" cy="14" r="5" fill="#f48fb1"/>'
        + '<path d="M16 20 q16 -4 32 -8" stroke="#ec407a" stroke-width="3" fill="none" stroke-linecap="round"/>'
        + '<path d="M22 36 l10 -14 l10 14z" fill="#f06292"/>'
        + '<path d="M30 36 l-6 18 M34 36 l12 8" stroke="#ec407a" stroke-width="3" stroke-linecap="round"/>',
    'band-musician': STAGE
        + PERSON(20, 24, '#42a5f5') + PERSON(44, 24, '#ff7043')
        + '<ellipse cx="26" cy="38" rx="6" ry="4" fill="#ffd54f"/><path d="M30 35 l10 -10" stroke="#ffd54f" stroke-width="2.5"/>'
        + '<text x="32" y="16" font-family="sans-serif" font-size="11" fill="#fff59d" text-anchor="middle">♪ ♫</text>',
    'opera-singer': STAGE
        + '<circle cx="32" cy="20" r="8" fill="#ffcc80"/><circle cx="29" cy="18" r="1.2" fill="#333"/><circle cx="35" cy="18" r="1.2" fill="#333"/>'
        + '<ellipse cx="32" cy="24" rx="2.5" ry="3.5" fill="#b71c1c"/>'
        + '<path d="M18 48 v-10 q0 -8 14 -8 q14 0 14 8 v10z" fill="#212121"/>'
        + '<path d="M28 30 l4 8 l4 -8z" fill="#fafafa"/><path d="M29 31 l3 2 l3 -2 l-3 3z" fill="#e53935"/>',
    'player': '<rect width="64" height="64" rx="8" fill="#c8e6c9"/><rect x="0" y="42" width="64" height="22" fill="#43a047"/>'
        + PERSON(26, 20, '#1e88e5')
        + '<path d="M30 34 l12 14 q2 3 6 0" stroke="#5d4037" stroke-width="3" fill="none" stroke-linecap="round"/>'
        + '<circle cx="48" cy="49" r="3.5" fill="#fafafa" stroke="#333"/>',
    # 6 Events
    'concert': STAGE
        + '<path d="M14 46 q18 -34 36 0z" fill="#ff8f00" opacity="0.85"/>'
        + '<circle cx="24" cy="40" r="3" fill="#212121"/><circle cx="32" cy="38" r="3" fill="#212121"/><circle cx="40" cy="40" r="3" fill="#212121"/>'
        + '<circle cx="16" cy="54" r="3" fill="#90caf9"/><circle cx="26" cy="54" r="3" fill="#f48fb1"/><circle cx="36" cy="54" r="3" fill="#a5d6a7"/><circle cx="46" cy="54" r="3" fill="#ffd54f"/>',
    'game': '<rect width="64" height="64" rx="8" fill="#1b5e20"/>'
        + '<rect x="8" y="14" width="48" height="36" fill="#43a047" stroke="#fafafa" stroke-width="2"/>'
        + '<path d="M32 14 v36" stroke="#fafafa" stroke-width="2"/><circle cx="32" cy="32" r="7" fill="none" stroke="#fafafa" stroke-width="2"/>'
        + '<circle cx="32" cy="32" r="3" fill="#fafafa"/>',
    'opera': STAGE
        + '<circle cx="32" cy="24" r="6" fill="#ffe0b2"/>'
        + '<path d="M18 30 l14 -2 l14 2" stroke="#ffd54f" stroke-width="3" fill="none" stroke-linecap="round"/>'
        + '<path d="M22 46 l10 -16 l10 16z" fill="#7b1fa2"/>'
        + '<text x="18" y="18" font-family="sans-serif" font-size="10" fill="#ffd54f">♪</text><text x="46" y="18" font-family="sans-serif" font-size="10" fill="#ffd54f">♫</text>',
    'play': STAGE
        + PERSON(24, 24, '#ffd54f') + PERSON(40, 24, '#4fc3f7')
        + '<path d="M28 32 l8 -4" stroke="#fafafa" stroke-width="2" stroke-dasharray="2 2"/>',
    'exhibit': '<rect width="64" height="64" rx="8" fill="#efebe9"/>'
        + '<rect x="18" y="38" width="28" height="18" fill="#8d6e63"/>'
        + '<ellipse cx="32" cy="24" rx="9" ry="12" fill="#4e342e"/>'
        + '<circle cx="29" cy="23" r="1.2" fill="#ffd54f"/><circle cx="35" cy="23" r="1.2" fill="#ffd54f"/>'
        + '<path d="M24 14 q8 -8 16 0" stroke="#ffd54f" stroke-width="2" fill="none"/>',
    'ballet': STAGE
        + '<circle cx="22" cy="20" r="4" fill="#ffcc80"/><path d="M14 34 l8 -10 l8 10z" fill="#ff7043"/>'
        + '<circle cx="42" cy="18" r="4" fill="#ffcc80"/><path d="M34 32 l8 -10 l8 10z" fill="#ff7043"/>'
        + '<path d="M14 38 l16 -2 M34 36 l16 -4" stroke="#ffcc80" stroke-width="2.5" stroke-linecap="round"/>',
    # 8 Grammar icons (Present perfect with ever & never)
    'china': '<rect width="64" height="64" rx="8" fill="#ffebee"/>'
        + '<rect x="10" y="14" width="44" height="28" rx="3" fill="#d32f2f"/>'
        + '<text x="20" y="29" font-family="sans-serif" font-size="12" fill="#ffd54f">★</text>'
        + TXT("I've visited China", 56, 6, '#b71c1c'),
    'australia': '<rect width="64" height="64" rx="8" fill="#e3f2fd"/>'
        + '<path d="M16 34 q6 -14 20 -12 q14 2 14 14 q-4 10 -16 8 q-12 2 -18 -10z" fill="#ff8f00"/>'
        + TXT("hasn't been to AU", 56, 6, '#0d47a1'),
    'russian-food': '<rect width="64" height="64" rx="8" fill="#fff3e0"/>'
        + '<path d="M14 30 h36 q0 14 -18 14 q-18 0 -18 -14z" fill="#e53935"/>'
        + '<ellipse cx="32" cy="30" rx="18" ry="4" fill="#ff8a65"/>'
        + '<path d="M24 20 q2 -4 0 -8 M32 20 q2 -4 0 -8 M40 20 q2 -4 0 -8" stroke="#8d6e63" stroke-width="2" fill="none"/>'
        + TXT('never tried', 57, 6.5, '#bf360c'),
    'classical-music': '<rect width="64" height="64" rx="8" fill="#ede7f6"/>'
        + '<text x="32" y="38" font-family="sans-serif" font-size="28" font-weight="bold" fill="#5e35b1" text-anchor="middle">𝄞</text>'
        + TXT('Have you ever…?', 57, 6, '#4527a0'),
    'castles': '<rect width="64" height="64" rx="8" fill="#e8eaf6"/>'
        + '<rect x="14" y="22" width="36" height="24" fill="#90a4ae"/>'
        + '<rect x="14" y="16" width="8" height="8" fill="#78909c"/><rect x="28" y="16" width="8" height="8" fill="#78909c"/><rect x="42" y="16" width="8" height="8" fill="#78909c"/>'
        + '<path d="M27 46 v-10 q5 -6 10 0 v10z" fill="#455a64"/>'
        + TXT("I've visited", 57, 6.5, '#263238'),
    'badminton': '<rect width="64" height="64" rx="8" fill="#e8f5e9"/>'
        + '<ellipse cx="26" cy="24" rx="9" ry="12" fill="none" stroke="#2e7d32" stroke-width="2.5"/>'
        + '<path d="M32 34 l10 12" stroke="#2e7d32" stroke-width="3" stroke-linecap="round"/>'
        + '<circle cx="46" cy="22" r="3" fill="#fafafa" stroke="#333"/><path d="M46 19 l-4 -7 h8z" fill="#fafafa" stroke="#333"/>'
        + TXT("hasn't played", 57, 6.5, '#1b5e20'),
    'famous-person': '<rect width="64" height="64" rx="8" fill="#fffde7"/>'
        + '<text x="32" y="39" font-family="sans-serif" font-size="28" fill="#fbc02d" text-anchor="middle">★</text>'
        + TXT('never seen', 57, 6.5, '#f57f17'),
    'indian-food': '<rect width="64" height="64" rx="8" fill="#fff3e0"/>'
        + '<rect x="14" y="24" width="36" height="18" rx="4" fill="#f57c00"/><rect x="12" y="22" width="40" height="4" rx="2" fill="#e65100"/>'
        + '<path d="M26 22 v-4 h12 v4" stroke="#5d4037" stroke-width="2" fill="none"/>'
        + TXT("I've cooked", 57, 6.5, '#bf360c'),
}

for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n'
    )
print(len(ICONS), 'icons')
