#!/usr/bin/env python3
"""Flat SVG cards for public/img/past-be (Basic 1 / 7A Simple past: be). Original artwork.
Run once: python3 scripts/draw-past-be-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'past-be'
OUT.mkdir(parents=True, exist_ok=True)
def card(bg, color, big, small, size=13, sub='#333'):
    return (f'<rect width="64" height="64" rx="8" fill="{bg}"/><rect x="6" y="12" width="52" height="26" rx="5" fill="{color}"/>'
            f'<text x="32" y="30" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="#fff" text-anchor="middle">{big}</text>'
            f'<text x="32" y="54" font-family="sans-serif" font-size="6" font-weight="bold" fill="{sub}" text-anchor="middle">{small}</text>')
ICONS = {
    'was': card('#e3f2fd', '#1e88e5', 'was', 'I / he / she / it'),
    'were': card('#e8f5e9', '#43a047', 'were', 'you / we / they'),
    'wasnt': card('#ffebee', '#e53935', "wasn't", 'was not', 12),
    'werent': card('#fff3e0', '#ef6c00', "weren't", 'were not', 11),
    'q-was': card('#ede7f6', '#7e57c2', 'Was she…?', 'question', 10),
    'q-were': card('#f3e5f5', '#ab47bc', 'Were they…?', 'question', 9),
    'yes-no': card('#fffde7', '#fbc02d', 'Yes, I was.', 'No, I wasn’t.', 9),
    'past': '<rect width="64" height="64" rx="8" fill="#eceff1"/><circle cx="32" cy="28" r="16" fill="#fff" stroke="#37474f" stroke-width="3"/><path d="M32 28 V17 M32 28 L24 32" stroke="#37474f" stroke-width="3" stroke-linecap="round"/><path d="M10 50 h-6 l4 -4 M4 50 l4 4" stroke="#37474f" stroke-width="2" fill="none"/><text x="32" y="58" font-family="sans-serif" font-size="6" font-weight="bold" fill="#37474f" text-anchor="middle">yesterday / last night</text>',
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
