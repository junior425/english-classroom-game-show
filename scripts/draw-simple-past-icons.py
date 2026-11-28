#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/simple-past (Basic 2 / 8C Simple past: regular verbs & past time expressions). Original artwork.
Run once: python3 scripts/draw-simple-past-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'simple-past'
OUT.mkdir(parents=True, exist_ok=True)
BG = '<rect width="64" height="64" rx="8" fill="#e8eaf6"/>'
def label(t, y=60, size=6, fill='#1a237e'):
    return f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
def rule(base, past, color):
    return (BG + f'<rect x="6" y="14" width="24" height="18" rx="4" fill="#fff" stroke="{color}" stroke-width="2"/>'
            f'<text x="18" y="26" font-family="sans-serif" font-size="7" fill="#333" text-anchor="middle">{base}</text>'
            f'<path d="M32 23 h6 l-2 -3 M38 23 l-2 3" stroke="#333" stroke-width="2" fill="none"/>'
            f'<rect x="40" y="14" width="20" height="18" rx="4" fill="{color}"/>'
            f'<text x="50" y="26" font-family="sans-serif" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">{past}</text>')
def calendar(top, color):
    return (BG + f'<rect x="12" y="12" width="40" height="36" rx="4" fill="#fff" stroke="#1a237e" stroke-width="2"/>'
            f'<rect x="12" y="12" width="40" height="10" rx="4" fill="{color}"/>'
            f'<text x="32" y="36" font-family="sans-serif" font-size="7" font-weight="bold" fill="#333" text-anchor="middle">{top}</text>')
ICONS = {
    'rule-ed': rule('work', 'worked', '#43a047') + label('+ -ed'),
    'rule-d': rule('dance', 'danced', '#1e88e5') + label('-e → + -d'),
    'rule-ied': rule('study', 'studied', '#8e24aa') + label('consonant + y → -ied'),
    'rule-yed': rule('play', 'played', '#fb8c00') + label('vowel + y → + -ed'),
    'rule-double': rule('stop', 'stopped', '#e53935') + label('double consonant + -ed'),
    'negative': BG + '<rect x="8" y="16" width="48" height="20" rx="4" fill="#e53935"/><text x="32" y="29" font-family="sans-serif" font-size="7" font-weight="bold" fill="#fff" text-anchor="middle">didn\'t + base</text>' + label("I didn't enjoy the movie."),
    'last': calendar('last', '#1e88e5') + label('last night / week / year'),
    'yesterday': calendar('yesterday', '#43a047') + label('yesterday morning'),
    'ago': calendar('ago', '#fb8c00') + '<path d="M18 44 h28 l-4 -3 M46 44 l-4 3" stroke="#333" stroke-width="2" fill="none"/>' + label('two days / five years ago'),
    'in': calendar('in', '#8e24aa') + label('in 1990 / the 1930s'),
    'waiter': BG + '<circle cx="32" cy="20" r="8" fill="#f1c27d"/><path d="M20 48 v-8 q0 -10 12 -10 q12 0 12 10 v8z" fill="#212121"/><path d="M28 32 l4 6 l4 -6" fill="#fff"/><circle cx="48" cy="26" r="6" fill="#fff" stroke="#999" stroke-width="2"/>' + label('worked as a waiter'),
    'bike': BG + '<circle cx="18" cy="42" r="9" fill="none" stroke="#333" stroke-width="3"/><circle cx="46" cy="42" r="9" fill="none" stroke="#333" stroke-width="3"/><path d="M18 42 l10 -16 h12 l6 16 M28 26 l-4 0 M40 26 l-2 -6 h4" stroke="#e53935" stroke-width="3" fill="none"/>' + label('wanted a bike'),
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
