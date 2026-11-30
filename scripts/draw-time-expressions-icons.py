#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/time-expressions (Basic 1 / 7C Time expressions). Original artwork.
Run once: python3 scripts/draw-time-expressions-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'time-expressions'
OUT.mkdir(parents=True, exist_ok=True)
BG = '<rect width="64" height="64" rx="8" fill="#e3f2fd"/>'
def label(t, y=60, size=6, fill='#0d47a1'):
    return f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
def box(t, color, size=9, y=14):
    return f'<rect x="6" y="{y}" width="52" height="24" rx="5" fill="{color}"/><text x="32" y="{y+17}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="#fff" text-anchor="middle">{t}</text>'
CAL = '<rect x="14" y="12" width="36" height="34" rx="3" fill="#fff" stroke="#0d47a1" stroke-width="2"/><rect x="14" y="12" width="36" height="8" fill="#e53935"/>'
CLOCK = '<circle cx="32" cy="28" r="16" fill="#fff" stroke="#0d47a1" stroke-width="3"/><path d="M32 28 V17 M32 28 L40 32" stroke="#0d47a1" stroke-width="3" stroke-linecap="round"/>'
ICONS = {
    'last': BG + box('last night / week', '#6a1b9a', 8) + '<path d="M44 46 h-24 l5 -5 M20 46 l5 5" stroke="#6a1b9a" stroke-width="3" fill="none"/>' + label('last'),
    'ago': BG + box('two days ago', '#8e24aa') + '<path d="M50 46 h-36 l5 -5 M14 46 l5 5" stroke="#8e24aa" stroke-width="3" fill="none"/>' + label('ago'),
    'yesterday': BG + CAL + '<text x="32" y="38" font-family="sans-serif" font-size="12" font-weight="bold" fill="#0d47a1" text-anchor="middle">−1</text>' + label('yesterday'),
    'at-times': BG + CLOCK + label('at 9:00 / at midnight'),
    'on-days': BG + CAL + '<text x="32" y="38" font-family="sans-serif" font-size="9" font-weight="bold" fill="#0d47a1" text-anchor="middle">MON</text>' + label('on Monday'),
    'on-dates': BG + CAL + '<text x="32" y="38" font-family="sans-serif" font-size="11" font-weight="bold" fill="#0d47a1" text-anchor="middle">24</text>' + label('on April 24'),
    'in-years': BG + box('2001', '#1e88e5', 14) + label('in 2001'),
    'in-decades': BG + box('1990s', '#1565c0', 13) + label('in the 1990s'),
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
