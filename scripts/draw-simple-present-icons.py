#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/simple-present (Basic 1 / 3A Simple present I, you, we, they). Original artwork.
Run once: python3 scripts/draw-simple-present-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'simple-present'
OUT.mkdir(parents=True, exist_ok=True)
BG = '<rect width="64" height="64" rx="8" fill="#f3e5f5"/>'
def label(t, y=60, size=6, fill='#4a148c'):
    return f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
def box(t, color, size=9):
    return f'<rect x="8" y="14" width="48" height="24" rx="5" fill="{color}"/><text x="32" y="31" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="#fff" text-anchor="middle">{t}</text>'
def person(x, skin, shirt, y=22):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{skin}"/><path d="M{x-8} {y+22} v-8 q0 -7 8 -7 q8 0 8 7 v8z" fill="{shirt}"/>'
ICONS = {
    'affirmative': BG + box('+  I have', '#43a047') + label('I have a big breakfast.'),
    'negative': BG + box("−  don't", '#e53935') + label("We don't drink coffee."),
    'question': BG + box('?  Do you…', '#1e88e5') + label('Do you have breakfast?'),
    'short-answer': BG + box("Yes, I do.", '#8e24aa', 8) + label("No, I don't."),
    'i': BG + person(32, '#f1c27d', '#1e88e5') + label('I'),
    'you': BG + person(32, '#c68642', '#43a047') + '<path d="M6 28 h12 l-4 -4 M18 28 l-4 4" stroke="#4a148c" stroke-width="3" fill="none"/>' + label('you'),
    'we': BG + person(22, '#f1c27d', '#1e88e5') + person(42, '#c68642', '#e53935') + label('we'),
    'they': BG + person(20, '#8d5524', '#43a047') + person(44, '#f1c27d', '#8e24aa') + '<path d="M4 28 h8 l-3 -3 M12 28 l-3 3" stroke="#4a148c" stroke-width="2" fill="none"/>' + label('they'),
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
