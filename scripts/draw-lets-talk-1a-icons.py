#!/usr/bin/env python3
"""Flat SVG cards for public/img/lets-talk-1a (Let's Talk / 1A Attitudes and emotions + present aspects). Original artwork.
Run once: python3 scripts/draw-lets-talk-1a-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'lets-talk-1a'
OUT.mkdir(parents=True, exist_ok=True)
def face(mouth, bg='#fff8e1', skin='#ffcc80', extra=''):
    return (f'<rect width="64" height="64" rx="8" fill="{bg}"/><circle cx="32" cy="30" r="18" fill="{skin}"/>'
            f'<circle cx="25" cy="26" r="2.5" fill="#333"/><circle cx="39" cy="26" r="2.5" fill="#333"/>{mouth}{extra}')
def label(t, y=58, size=6, fill='#4e342e'):
    return f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
def card(bg, color, big, small, size=11):
    return (f'<rect width="64" height="64" rx="8" fill="{bg}"/><rect x="4" y="12" width="56" height="26" rx="5" fill="{color}"/>'
            f'<text x="32" y="30" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="#fff" text-anchor="middle">{big}</text>'
            f'<text x="32" y="54" font-family="sans-serif" font-size="6" font-weight="bold" fill="#333" text-anchor="middle">{small}</text>')
SMILE = '<path d="M24 36 Q32 44 40 36" stroke="#333" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
BIG_SMILE = '<path d="M22 34 Q32 48 42 34 Z" fill="#c62828"/>'
FROWN = '<path d="M24 40 Q32 32 40 40" stroke="#333" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
FLAT = '<path d="M25 38 H39" stroke="#333" stroke-width="2.5" stroke-linecap="round"/>'
OPEN = '<ellipse cx="32" cy="39" rx="5" ry="6" fill="#333"/>'
SMIRK = '<path d="M26 38 Q34 42 40 35" stroke="#333" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
MOON = '<circle cx="52" cy="10" r="7" fill="#fdd835"/><circle cx="55" cy="8" r="6" fill="#fff8e1"/>'
TEAR = '<path d="M40 30 q3 5 0 7 q-3 -2 0 -7" fill="#4fc3f7"/>'
ICONS = {
    'throw-yourself-into': face(OPEN, '#e3f2fd', extra='<path d="M8 50 L20 44 M56 50 L44 44" stroke="#1e88e5" stroke-width="3" stroke-linecap="round"/>') + label('throw yourself into'),
    'cheer-up': face(SMILE, '#e8f5e9', extra='<path d="M10 20 L14 12 M54 20 L50 12" stroke="#43a047" stroke-width="3" stroke-linecap="round"/>') + label('cheer up'),
    'feel-down': face(FROWN, '#eceff1', '#ffe0b2', TEAR) + label('feel down'),
    'get-carried-away': face(OPEN, '#fff3e0', extra='<path d="M6 54 q8 -6 16 0 t16 0 t16 0" stroke="#ef6c00" stroke-width="2" fill="none"/>') + label('get carried away'),
    'come-across-as': face(FLAT, '#f3e5f5', extra='<rect x="40" y="36" width="14" height="14" rx="2" fill="#ab47bc"/><circle cx="47" cy="41" r="2" fill="#fff"/><path d="M44 46 Q47 48 50 46" stroke="#fff" stroke-width="1.5" fill="none"/>') + label('come across as'),
    'get-into': face(SMILE, '#e0f7fa', extra='<path d="M44 44 L56 36 L58 46 Z" fill="#8d6e63"/><path d="M40 52 L54 42" stroke="#5d4037" stroke-width="3" stroke-linecap="round"/>') + label('get into (a hobby)'),
    'over-the-moon': face(BIG_SMILE, '#1a237e', extra=MOON) + label('be over the moon', fill='#fff'),
    'bright-side': face(SMILE, '#fffde7', extra='<circle cx="12" cy="12" r="6" fill="#fdd835"/><path d="M12 2 V5 M12 19 V22 M2 12 H5 M19 12 H22" stroke="#fdd835" stroke-width="2"/>') + label('look on the bright side'),
    'on-the-ball': face(SMILE, '#e8f5e9', extra='<circle cx="52" cy="48" r="7" fill="#f57c00" stroke="#333" stroke-width="1.5"/><path d="M8 20 L14 14 M8 28 H16" stroke="#43a047" stroke-width="2" stroke-linecap="round"/>') + label('be on the ball'),
    'keep-your-cool': face(FLAT, '#e1f5fe', extra='<path d="M8 10 l4 4 l-4 4 M52 46 l4 4 l-4 4 M10 46 L14 50 L10 54" stroke="#4fc3f7" stroke-width="2" fill="none"/>') + label('keep your cool'),
    'green-with-envy': face(FROWN, '#f1f8e9', '#a5d6a7', '<circle cx="52" cy="48" r="7" fill="#fdd835"/><text x="52" y="51" font-family="sans-serif" font-size="8" fill="#333" text-anchor="middle">$</text>') + label('be green with envy'),
    'down-to-earth': face(SMILE, '#efebe9', extra='<rect x="6" y="50" width="52" height="6" rx="2" fill="#8d6e63"/><path d="M14 50 V46 M50 50 V46" stroke="#43a047" stroke-width="3"/>') + label('be down to earth'),
    'open-minded': face(SMILE, '#e0f7fa', extra='<path d="M18 14 q14 -14 28 0" stroke="#00acc1" stroke-width="3" fill="none" stroke-dasharray="3 2"/>') + label('open-minded'),
    'courageous': face(FLAT, '#ffebee', extra='<path d="M46 44 L52 36 L58 44 L52 52 Z" fill="#e53935"/>') + label('courageous'),
    'conscientious': face(FLAT, '#e8eaf6', extra='<rect x="42" y="38" width="16" height="18" rx="2" fill="#fff" stroke="#3949ab" stroke-width="1.5"/><path d="M45 44 H55 M45 48 H55 M45 52 H52" stroke="#3949ab" stroke-width="1.5"/>') + label('conscientious'),
    'sarcastic': face(SMIRK, '#fff3e0', extra='<path d="M22 20 L28 23" stroke="#333" stroke-width="2"/>') + label('sarcastic'),
    'astonished': face(OPEN, '#fce4ec', extra='<circle cx="25" cy="26" r="4" fill="none" stroke="#333" stroke-width="1.5"/><circle cx="39" cy="26" r="4" fill="none" stroke="#333" stroke-width="1.5"/><text x="54" y="16" font-family="sans-serif" font-size="14" font-weight="bold" fill="#d81b60">!</text>') + label('astonished'),
    'thankful': face(SMILE, '#fff8e1', extra='<path d="M44 46 q4 -6 8 0 q4 -6 8 0 q0 6 -8 10 q-8 -4 -8 -10" fill="#e53935"/>') + label('thankful'),
    'disgusted': face('<path d="M24 40 q4 -4 8 0 t8 0" stroke="#333" stroke-width="2.5" fill="none"/>', '#f1f8e9', '#c5e1a5') + label('disgusted'),
    'simple-present': card('#e3f2fd', '#1e88e5', 'It snows here.', 'habit / fact', 9),
    'present-continuous': card('#e8f5e9', '#43a047', "I'm walking out.", 'in progress / temporary', 9),
    'present-perfect': card('#fff3e0', '#ef6c00', "I've read it.", 'past → now, no time', 9),
    'present-perfect-continuous': card('#f3e5f5', '#8e24aa', "I've been painting.", 'long action, still / just finished', 8),
    'always-ing': card('#ffebee', '#e53935', "You're always…", 'annoying habit', 9),
    'state-verb': card('#eceff1', '#546e7a', 'I have 3 teachers.', 'state verb: no -ing', 8),
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
