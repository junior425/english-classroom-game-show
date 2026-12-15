#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/vacation-11c (Basic 2 / 11C Vacation activities + be going to). Original artwork.
Run once: python3 scripts/draw-vacation-11c-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'vacation-11c'
OUT.mkdir(parents=True, exist_ok=True)

BG = '<rect width="64" height="64" rx="8" fill="#e3f2fd"/>'
SKY = '<rect width="64" height="64" rx="8" fill="#bbdefb"/><circle cx="52" cy="12" r="6" fill="#ffd54f"/>'
NIGHT = '<rect width="64" height="64" rx="8" fill="#1a237e"/><circle cx="48" cy="14" r="7" fill="#fff59d"/><circle cx="51" cy="12" r="6" fill="#1a237e"/>'
TXT = lambda t, y=59, size=7, fill='#1e293b': f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
PERSON = lambda x, y, fill: f'<circle cx="{x}" cy="{y}" r="4" fill="{fill}"/><path d="M{x-4} {y+14} v-7 q0 -4 4 -4 q4 0 4 4 v7z" fill="{fill}"/>'

ICONS = {
    'go-sightseeing': SKY
        + '<rect x="10" y="26" width="44" height="24" fill="#d7ccc8" stroke="#8d6e63"/>'
        + '<path d="M8 26 l24 -12 l24 12z" fill="#a1887f"/>'
        + '<rect x="16" y="32" width="6" height="18" fill="#efebe9"/><rect x="29" y="32" width="6" height="18" fill="#efebe9"/><rect x="42" y="32" width="6" height="18" fill="#efebe9"/>'
        + '<rect x="20" y="42" width="16" height="11" rx="2" fill="#263238"/><circle cx="28" cy="47.5" r="3.5" fill="#90caf9"/><rect x="24" y="40" width="5" height="2" fill="#263238"/>',
    'go-surfing': SKY
        + '<path d="M0 40 q16 -10 32 0 t32 0 v24 h-64z" fill="#29b6f6"/>'
        + '<path d="M0 48 q16 -6 32 0 t32 0 v16 h-64z" fill="#0288d1"/>'
        + '<ellipse cx="32" cy="42" rx="18" ry="4" transform="rotate(-14 32 42)" fill="#ffca28" stroke="#f57f17"/>'
        + PERSON(32, 22, '#e53935'),
    'go-to-the-beach': SKY
        + '<rect x="0" y="34" width="64" height="12" fill="#29b6f6"/>'
        + '<rect x="0" y="44" width="64" height="20" fill="#ffe082"/>'
        + '<path d="M18 46 l-2 -24" stroke="#6d4c41" stroke-width="2.5"/>'
        + '<path d="M6 24 q10 -12 22 -2z" fill="#e53935"/><path d="M16 22 q6 -8 12 0z" fill="#fafafa"/>'
        + PERSON(44, 34, '#1e88e5'),
    'go-to-the-mountains': SKY
        + '<path d="M2 54 l18 -30 l18 30z" fill="#78909c"/><path d="M14 34 l6 -10 l6 10 l-3 -2 l-3 2 l-3 -2z" fill="#fafafa"/>'
        + '<path d="M24 54 l20 -34 l20 34z" fill="#546e7a"/><path d="M38 30 l6 -10 l6 10 l-3 -2 l-3 2 l-3 -2z" fill="#fafafa"/>'
        + '<rect x="0" y="50" width="64" height="14" fill="#66bb6a"/>',
    'go-hiking': SKY
        + '<path d="M0 48 l20 -16 l18 10 l26 -14 v36 h-64z" fill="#81c784"/>'
        + '<path d="M10 60 q18 -14 44 -16" stroke="#8d6e63" stroke-width="4" fill="none"/>'
        + '<rect x="22" y="24" width="7" height="12" rx="2" fill="#ef5350"/>'
        + PERSON(32, 20, '#1e88e5')
        + '<path d="M38 30 l6 16" stroke="#5d4037" stroke-width="2"/>',
    'relax-on-the-beach': SKY
        + '<rect x="0" y="32" width="64" height="12" fill="#29b6f6"/>'
        + '<rect x="0" y="42" width="64" height="22" fill="#ffe082"/>'
        + '<path d="M16 48 h28 l6 -8" stroke="#8d6e63" stroke-width="3" fill="none"/>'
        + '<path d="M20 48 v6 M42 48 v6" stroke="#8d6e63" stroke-width="2.5"/>'
        + '<circle cx="44" cy="36" r="4" fill="#ff7043"/><path d="M20 45 h20" stroke="#1e88e5" stroke-width="5" stroke-linecap="round"/>',
    'relax-by-the-pool': BG
        + '<rect x="0" y="10" width="64" height="28" fill="#29b6f6"/>'
        + '<path d="M6 18 h14 M28 26 h18 M12 32 h12" stroke="#b3e5fc" stroke-width="2" stroke-linecap="round"/>'
        + '<rect x="0" y="38" width="64" height="26" fill="#eceff1"/>'
        + '<path d="M14 52 h30 l6 -8" stroke="#546e7a" stroke-width="3" fill="none"/>'
        + '<path d="M18 52 v6 M42 52 v6" stroke="#546e7a" stroke-width="2.5"/>'
        + '<circle cx="44" cy="40" r="4" fill="#ffb74d"/><path d="M18 49 h22" stroke="#43a047" stroke-width="5" stroke-linecap="round"/>',
    'stay-at-a-hotel': BG
        + '<rect x="14" y="10" width="36" height="44" rx="2" fill="#5c6bc0"/>'
        + '<rect x="20" y="16" width="6" height="6" fill="#fff59d"/><rect x="30" y="16" width="6" height="6" fill="#fff59d"/><rect x="40" y="16" width="6" height="6" fill="#fff59d"/>'
        + '<rect x="20" y="26" width="6" height="6" fill="#fff59d"/><rect x="30" y="26" width="6" height="6" fill="#fff59d"/><rect x="40" y="26" width="6" height="6" fill="#fff59d"/>'
        + '<rect x="27" y="40" width="10" height="14" fill="#ffd54f"/>'
        + TXT('HOTEL', 61, 6.5, '#1e3a8a'),
    'stay-at-an-apartment': BG
        + '<rect x="10" y="14" width="44" height="40" rx="2" fill="#ffcc80" stroke="#e65100"/>'
        + '<rect x="16" y="20" width="12" height="10" fill="#b3e5fc" stroke="#555"/>'
        + '<rect x="36" y="20" width="12" height="10" fill="#b3e5fc" stroke="#555"/>'
        + '<rect x="14" y="38" width="22" height="10" rx="2" fill="#e53935"/><rect x="16" y="35" width="7" height="4" rx="1" fill="#fafafa"/>'
        + '<rect x="42" y="34" width="8" height="14" rx="1" fill="#1e88e5"/><path d="M46 34 v-4" stroke="#333" stroke-width="2"/>',
    'stay-at-a-campsite': SKY
        + '<rect x="0" y="44" width="64" height="20" fill="#66bb6a"/>'
        + '<path d="M8 48 l4 -14 l4 14z M48 48 l5 -16 l5 16z" fill="#2e7d32"/>'
        + '<path d="M14 50 l18 -26 l18 26z" fill="#ef5350"/>'
        + '<path d="M26 50 l6 -14 l6 14z" fill="#37474f"/>',
    'stay-with-friends': BG
        + '<path d="M8 28 l24 -16 l24 16 v26 h-48z" fill="#fff3e0" stroke="#fb8c00"/>'
        + '<path d="M6 28 l26 -18 l26 18" stroke="#e65100" stroke-width="3" fill="none"/>'
        + PERSON(22, 32, '#1e88e5') + PERSON(34, 32, '#e53935') + PERSON(45, 32, '#43a047'),
    'visit-a-museum': BG
        + '<rect x="6" y="10" width="52" height="44" fill="#efebe9" stroke="#8d6e63"/>'
        + '<rect x="12" y="16" width="16" height="18" fill="#ffd54f" stroke="#5d4037" stroke-width="2"/>'
        + '<circle cx="20" cy="24" r="4" fill="#e53935"/>'
        + '<rect x="36" y="16" width="16" height="18" fill="#81d4fa" stroke="#5d4037" stroke-width="2"/>'
        + '<path d="M38 30 l6 -8 l6 8z" fill="#2e7d32"/>'
        + PERSON(26, 40, '#1e88e5') + PERSON(38, 40, '#8e24aa'),
    # Grammar icons (be going to & future time expressions)
    'tonight': NIGHT
        + '<circle cx="16" cy="18" r="1.5" fill="#fff"/><circle cx="28" cy="12" r="1.5" fill="#fff"/><circle cx="22" cy="28" r="1.5" fill="#fff"/>'
        + TXT('TONIGHT', 48, 8, '#fff59d'),
    'tomorrow-morning': SKY
        + '<rect x="10" y="16" width="44" height="32" rx="3" fill="#fafafa" stroke="#1e88e5"/>'
        + '<rect x="10" y="16" width="44" height="8" fill="#1e88e5"/>'
        + '<text x="32" y="38" font-family="sans-serif" font-size="8" font-weight="bold" fill="#1e293b" text-anchor="middle">TUE AM</text>'
        + TXT('tomorrow morning', 58, 5.5, '#1e3a8a'),
    'this-weekend': BG
        + '<rect x="8" y="12" width="48" height="36" rx="3" fill="#fafafa" stroke="#43a047"/>'
        + '<rect x="8" y="12" width="48" height="9" fill="#43a047"/>'
        + '<text x="32" y="36" font-family="sans-serif" font-size="10" font-weight="bold" fill="#2e7d32" text-anchor="middle">SAT·SUN</text>'
        + TXT('this weekend', 58, 6.5, '#2e7d32'),
    'next-week': BG
        + '<rect x="8" y="12" width="48" height="36" rx="3" fill="#fafafa" stroke="#8e24aa"/>'
        + '<rect x="8" y="12" width="48" height="9" fill="#8e24aa"/>'
        + '<path d="M20 32 h18 M32 26 l6 6 l-6 6" stroke="#8e24aa" stroke-width="3" fill="none" stroke-linecap="round"/>'
        + TXT('next week', 58, 7, '#6a1b9a'),
    'next-month': BG
        + '<rect x="8" y="12" width="48" height="36" rx="3" fill="#fafafa" stroke="#fb8c00"/>'
        + '<rect x="8" y="12" width="48" height="9" fill="#fb8c00"/>'
        + '<text x="32" y="36" font-family="sans-serif" font-size="9" font-weight="bold" fill="#e65100" text-anchor="middle">MAR → APR</text>'
        + TXT('next month', 58, 6.5, '#e65100'),
    'guitar-plan': BG
        + '<ellipse cx="26" cy="40" rx="11" ry="12" fill="#d84315"/><circle cx="26" cy="40" r="3.5" fill="#3e2723"/>'
        + '<path d="M33 32 l18 -18" stroke="#5d4037" stroke-width="4" stroke-linecap="round"/>'
        + TXT('this evening', 59, 6.5, '#1e293b'),
    'no-car': BG
        + '<path d="M12 42 v-8 l6 -8 h28 l6 8 v8z" fill="#78909c"/><circle cx="20" cy="44" r="4.5" fill="#222"/><circle cx="44" cy="44" r="4.5" fill="#222"/>'
        + '<circle cx="32" cy="34" r="18" fill="none" stroke="#e53935" stroke-width="3.5"/><path d="M19 21 l26 26" stroke="#e53935" stroke-width="3.5"/>'
        + TXT("aren't going to", 60, 6, '#c62828'),
    'surfing-class': SKY
        + '<path d="M0 44 q16 -8 32 0 t32 0 v20 h-64z" fill="#29b6f6"/>'
        + '<ellipse cx="32" cy="36" rx="6" ry="16" fill="#ffca28" stroke="#f57f17" stroke-width="1.5"/>'
        + TXT('surfing class', 59, 6.5, '#01579b'),
}

for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n'
    )
print(len(ICONS), 'icons')
