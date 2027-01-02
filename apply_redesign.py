#!/usr/bin/env python3
"""Apply the redesign to a current MENOCLONE Motors checkout without replacing its integrations."""
from pathlib import Path
import argparse, re, shutil
BASE=Path(__file__).resolve().parent
MARK='<!-- MNC-2027-REDESIGN -->'
HEAD='''<!-- MNC-2027-REDESIGN -->
<link rel="preload" href="assets/menoclone-motors-logo.webp" as="image">
<link rel="stylesheet" href="assets/mnc-redesign.css">
<link rel="stylesheet" href="assets/mnc-splash.css">
<script src="assets/mnc-splash.js"></script>
'''
SPLASH='''<div id="mnc-splash" aria-hidden="true"><img src="assets/menoclone-motors-logo.webp" alt="" width="697" height="440" fetchpriority="high"></div>'''
HERO='''<section class="intro mnc-hero-split" aria-label="MENOCLONE Motors introduction"><div class="mnc-hero-copy"><div class="eyebrow">MENOCLONE MOTORS / 2027 / CAROLINAS</div><h1>THE ART OF<br>LEARNING<br>THE MACHINE.</h1><p>Building an independent automotive learning garage with a focus on Audi and Volkswagen, electrical diagnostics, and the next generation of technicians.</p><div class="mnc-hero-actions"><a href="#engineering">Explore the garage <span aria-hidden="true">↗</span></a><a href="https://substack.com/@mncmotorsports" target="_blank" rel="noopener noreferrer">Read the journal <span aria-hidden="true">↗</span></a></div></div><div class="mnc-hero-logo"><img src="assets/menoclone-motors-logo.webp" alt="MENOCLONE MOTORS" width="697" height="440" fetchpriority="high"><span class="mnc-panel-tag">MNC / ORIGINALITY HAS ORIGINS.</span></div></section>
<div class="mnc-focus-strip"><strong>2027 / DEVELOPMENT FOCUS</strong><span>AUDI + VOLKSWAGEN</span><span>ASE A6 STUDY</span><span>BATTERY + CHARGING</span><span>ELECTRICAL DIAGNOSTICS</span></div>'''
def transform(source):
    if MARK in source:return source
    source,n=re.subn(r'</head\s*>',lambda m:HEAD+m[0],source,count=1,flags=re.I)
    if n!=1:raise ValueError('Missing head closing tag')
    source,n=re.subn(r'<body\b[^>]*>',lambda m:m[0]+SPLASH,source,count=1,flags=re.I)
    if n!=1:raise ValueError('Missing body opening tag')
    source,n=re.subn(r'<section\b(?=[^>]*\bclass=[\'"][^\'"]*\bmnc-hero-split\b)[^>]*>.*?</section\s*>',lambda _:HERO,source,count=1,flags=re.I|re.S)
    if n!=1:raise ValueError('Original homepage hero not found; no changes made')
    source=source.replace('THE FOUNDER / ODOT /','THE FOUNDER / SUPER ONETO /').replace('For founder <strong>Odot</strong>','For founder <strong>Super Oneto</strong>').replace('Odot wanted to understand','Super Oneto wanted to understand').replace('Follow Odot’s automotive','Follow Super Oneto’s automotive')
    return source

def main():
    ap=argparse.ArgumentParser();ap.add_argument('checkout',type=Path,help='Existing repository folder containing index.html');args=ap.parse_args();root=args.checkout.resolve();page=root/'index.html';original=page.read_text(encoding='utf-8');updated=transform(original)
    backup=root/'index.before-mnc-redesign.html.bak'
    if not backup.exists() and updated!=original:shutil.copy2(page,backup)
    (root/'assets').mkdir(exist_ok=True)
    for name in ['mnc-redesign.css','mnc-splash.css','mnc-splash.js','menoclone-motors-logo.webp']:
        a,b=BASE/'assets'/name,root/'assets'/name
        if a.resolve()!=b.resolve():shutil.copy2(a,b)
    page.write_text(updated,encoding='utf-8');print('Redesign applied. Keep the original backup local; commit index.html and the four assets only.')
if __name__=='__main__':main()
