#!/usr/bin/env python3
"""Flat SVG illustrations for public/img/activities (Basic 1 / 5C Activities + Object pronouns). Original artwork.
Run once: python3 scripts/draw-activities-icons.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img' / 'activities'
OUT.mkdir(parents=True, exist_ok=True)
BG = '<rect width="64" height="64" rx="8" fill="#e8f5e9"/>'
def label(t, y=60, size=6, fill='#1b5e20'):
    return f'<text x="32" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>'
def person(x, skin, shirt, y=22):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{skin}"/><path d="M{x-8} {y+22} v-8 q0 -7 8 -7 q8 0 8 7 v8z" fill="{shirt}"/>'
def box(t, color, size=9):
    return f'<rect x="8" y="14" width="48" height="24" rx="5" fill="{color}"/><text x="32" y="31" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="#fff" text-anchor="middle">{t}</text>'
ICONS = {
    'bike-riding': BG + '<circle cx="18" cy="40" r="9" fill="none" stroke="#333" stroke-width="3"/><circle cx="46" cy="40" r="9" fill="none" stroke="#333" stroke-width="3"/><path d="M18 40 L28 26 H40 L46 40 M28 26 L34 40" stroke="#e53935" stroke-width="3" fill="none"/><circle cx="34" cy="16" r="5" fill="#f1c27d"/>' + label('bike riding'),
    'cleaning': BG + '<rect x="30" y="10" width="4" height="34" fill="#8d6e63"/><path d="M22 44 h20 l4 10 h-28z" fill="#fdd835"/><path d="M8 50 q12 -6 24 0 q12 6 24 0" stroke="#4fc3f7" stroke-width="3" fill="none"/>' + label('cleaning'),
    'cooking': BG + '<path d="M14 30 h36 v14 q0 6 -6 6 h-24 q-6 0 -6 -6z" fill="#607d8b"/><rect x="10" y="28" width="44" height="4" fill="#37474f"/><path d="M24 24 q2 -6 0 -10 M32 24 q2 -6 0 -10 M40 24 q2 -6 0 -10" stroke="#bdbdbd" stroke-width="2" fill="none"/>' + label('cooking'),
    'dancing': BG + person(32, '#c68642', '#ec407a') + '<path d="M18 30 l6 6 M46 30 l-6 6" stroke="#c68642" stroke-width="4"/><text x="12" y="20" font-size="10">♪</text><text x="46" y="18" font-size="10">♫</text>' + label('dancing'),
    'going-out': BG + person(22, '#f1c27d', '#1e88e5') + person(42, '#8d5524', '#fdd835') + '<circle cx="54" cy="12" r="5" fill="#ffee58"/>' + label('going out'),
    'hiking': BG + '<path d="M4 50 L22 22 L34 40 L44 28 L60 50z" fill="#43a047"/><path d="M22 22 l4 6 h-8z" fill="#fff"/>' + person(30, '#f1c27d', '#e53935', 30).replace('r="6"', 'r="4"') + label('hiking'),
    'listening-to-music': BG + '<circle cx="32" cy="26" r="7" fill="#f1c27d"/><path d="M22 26 q0 -12 10 -12 q10 0 10 12" stroke="#333" stroke-width="3" fill="none"/><rect x="19" y="24" width="6" height="9" rx="2" fill="#333"/><rect x="39" y="24" width="6" height="9" rx="2" fill="#333"/><text x="50" y="20" font-size="10">♪</text>' + label('listening to music'),
    'meeting-friends': BG + person(16, '#f1c27d', '#1e88e5') + person(32, '#c68642', '#43a047') + person(48, '#8d5524', '#8e24aa') + label('meeting friends'),
    'reading': BG + '<path d="M12 20 h18 v26 h-18z" fill="#fff" stroke="#1e88e5" stroke-width="2"/><path d="M34 20 h18 v26 h-18z" fill="#fff" stroke="#1e88e5" stroke-width="2"/><path d="M16 26 h10 M16 31 h10 M16 36 h10 M38 26 h10 M38 31 h10 M38 36 h10" stroke="#90caf9" stroke-width="1.5"/>' + label('reading'),
    'running': BG + '<circle cx="36" cy="14" r="5" fill="#f1c27d"/><path d="M34 20 l-6 12 l-8 8 M34 20 l8 8 l6 -4 M28 32 l10 6 l2 10 M28 32 l-4 12" stroke="#e53935" stroke-width="4" fill="none" stroke-linecap="round"/>' + label('running'),
    'shopping': BG + '<path d="M16 24 h32 l-4 26 h-24z" fill="#ff7043"/><path d="M24 24 q0 -10 8 -10 q8 0 8 10" stroke="#333" stroke-width="3" fill="none"/>' + label('shopping'),
    'sleeping': BG + '<rect x="8" y="34" width="48" height="12" rx="3" fill="#5c6bc0"/><circle cx="18" cy="30" r="6" fill="#f1c27d"/><text x="38" y="26" font-family="sans-serif" font-size="12" font-weight="bold" fill="#1a237e">Zz</text>' + label('sleeping'),
    'swimming': BG + '<path d="M4 40 q8 -6 16 0 q8 6 16 0 q8 -6 16 0 q6 4 8 2 v16 h-56z" fill="#4fc3f7"/><circle cx="30" cy="32" r="6" fill="#f1c27d"/><path d="M36 36 l12 -6" stroke="#f1c27d" stroke-width="4"/>' + label('swimming'),
    'watching-tv-movies': BG + '<rect x="10" y="12" width="44" height="28" rx="3" fill="#333"/><rect x="14" y="16" width="36" height="20" fill="#4fc3f7"/><path d="M28 22 l10 4 l-10 4z" fill="#fff"/><rect x="28" y="40" width="8" height="5" fill="#333"/>' + label('watching TV / movies'),
    'me': BG + person(32, '#f1c27d', '#1e88e5') + '<path d="M50 26 h-10 l3 -3 M40 26 l3 3" stroke="#1b5e20" stroke-width="3" fill="none"/>' + label('I → me'),
    'you-obj': BG + person(32, '#c68642', '#43a047') + '<path d="M8 26 h10 l-3 -3 M18 26 l-3 3" stroke="#1b5e20" stroke-width="3" fill="none"/>' + label('you → you'),
    'him': BG + person(32, '#8d5524', '#1e88e5') + '<path d="M50 26 h-10 l3 -3 M40 26 l3 3" stroke="#1b5e20" stroke-width="3" fill="none"/>' + label('he → him'),
    'her': BG + person(32, '#f1c27d', '#ec407a') + '<path d="M24 20 q0 -8 8 -8 q8 0 8 8 v6 h-16z" fill="#6d4c41"/><circle cx="32" cy="22" r="6" fill="#f1c27d"/>' + '<path d="M50 30 h-8 l3 -3 M42 30 l3 3" stroke="#1b5e20" stroke-width="3" fill="none"/>' + label('she → her'),
    'it': BG + '<rect x="18" y="18" width="28" height="22" rx="4" fill="#ff7043"/><circle cx="32" cy="29" r="5" fill="#fff"/><path d="M54 29 h-6 l2 -2 M48 29 l2 2" stroke="#1b5e20" stroke-width="3" fill="none"/>' + label('it → it'),
    'us': BG + person(22, '#f1c27d', '#1e88e5') + person(42, '#c68642', '#e53935') + '<path d="M10 14 h8 M46 14 h8" stroke="#1b5e20" stroke-width="3"/>' + label('we → us'),
    'them': BG + person(20, '#8d5524', '#43a047') + person(44, '#f1c27d', '#8e24aa') + '<path d="M8 50 h48" stroke="#1b5e20" stroke-width="3"/>' + label('they → them'),
    'preposition': BG + box('with me / to him', '#1b5e20', 7) + label('after prepositions'),
}
for name, body in ICONS.items():
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{body}</svg>\n')
print(len(ICONS), 'icons')
