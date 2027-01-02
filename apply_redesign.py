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
def apply_v1(source):
    if MARK in source:return source
    source,n=re.subn(r'</head\s*>',lambda m:HEAD+m[0],source,count=1,flags=re.I)
    if n!=1:raise ValueError('Missing head closing tag')
    source,n=re.subn(r'<body\b[^>]*>',lambda m:m[0]+SPLASH,source,count=1,flags=re.I)
    if n!=1:raise ValueError('Missing body opening tag')
    source,n=re.subn(r'<section\b(?=[^>]*\bclass=[\'"][^\'"]*\bmnc-hero-split\b)[^>]*>.*?</section\s*>',lambda _:HERO,source,count=1,flags=re.I|re.S)
    if n!=1:raise ValueError('Original homepage hero not found; no changes made')
    source=source.replace('THE FOUNDER / ODOT /','THE FOUNDER / SUPER ONETO /').replace('For founder <strong>Odot</strong>','For founder <strong>Super Oneto</strong>').replace('Odot wanted to understand','Super Oneto wanted to understand').replace('Follow Odot’s automotive','Follow Super Oneto’s automotive')
    return source

FOUNDER_MARK='<!-- MNC-2027-FOUNDER-V2 -->'
PORTRAITS='''<!-- MNC-2027-FOUNDER-V2 -->
<div class="mnc-founder-portraits" aria-label="Portraits of Orion aka ONETO">
  <figure class="mnc-founder-photo mnc-founder-portrait"><img class="mnc-founder-portrait-image" src="assets/oneto-founder-01.webp" alt="Orion aka ONETO, founder of MENOCLONE MOTORS, crouching outdoors in a red plaid jacket" width="1086" height="1448" loading="lazy" decoding="async"><img class="mnc-founder-watermark" src="assets/menoclone-motors-logo.webp" alt="" aria-hidden="true" width="697" height="440" loading="lazy"></figure>
  <figure class="mnc-founder-photo mnc-founder-portrait"><img class="mnc-founder-portrait-image" src="assets/oneto-founder-02.webp" alt="Close-up portrait of Orion aka ONETO in sunglasses and a red beanie" width="1086" height="1448" loading="lazy" decoding="async"><img class="mnc-founder-watermark" src="assets/menoclone-motors-logo.webp" alt="" aria-hidden="true" width="697" height="440" loading="lazy"></figure>
</div>'''

def apply_v2(source):
    # Strip only the explicitly requested homepage features and their inactive controls.
    for ident in ('apprenticeship','locator-cards'):
        source=re.sub(r'<section\b(?=[^>]*\bid=[\'"]'+ident+r'[\'"])[^>]*>.*?</section\s*>','',source,flags=re.I|re.S)
        source=re.sub(r'<a\b(?=[^>]*\bhref=[\'"]#'+ident+r'[\'"])[^>]*>.*?</a\s*>','',source,flags=re.I|re.S)
    source=re.sub(r'<button\b(?=[^>]*\bid=[\'"]mnc-proposal-open[\'"])[^>]*>.*?</button\s*>','',source,flags=re.I|re.S)
    source=re.sub(r'<div\b(?=[^>]*\bclass=[\'"][^\'"]*\bmnc-resume-access\b)[^>]*>.*?</div\s*>','',source,flags=re.I|re.S)
    for ident in ('mnc-resume-dialog','mnc-proposal-dialog'):
        source=re.sub(r'<dialog\b(?=[^>]*\bid=[\'"]'+ident+r'[\'"])[^>]*>.*?</dialog\s*>','',source,flags=re.I|re.S)
    def remove_access_script(m):
        code=m.group(1).strip()
        if 'mnc-resume-dialog' in code or 'mnc-proposal-dialog' in code or code.startswith('window.MNC_RESUME_ENDPOINT='):
            return ''
        return m.group(0)
    source=re.sub(r'<script\b[^>]*>(.*?)</script\s*>',remove_access_script,source,flags=re.I|re.S)
    def update_founder(m):
        section=m.group(0)
        section=re.sub(r'(class=[\'"]mnc-founder-kicker[\'"][^>]*>).*?(</div>)',r'\1THE FOUNDER / ORION AKA (ONETO) / ORIGINALITY HAS ORIGINS\2',section,count=1,flags=re.S)
        section=section.replace('For founder <strong>Super Oneto</strong>','For founder <strong>Orion aka (ONETO)</strong>').replace('For founder <strong>Odot</strong>','For founder <strong>Orion aka (ONETO)</strong>').replace('Super Oneto wanted','ONETO wanted').replace('Odot wanted','ONETO wanted').replace('Follow Super Oneto’s','Follow ONETO’s').replace('Follow Odot’s','Follow ONETO’s').replace('VISIT OUR MOTORSPORTS BLOG','VISIT OUR MOTORS BLOG')
        if FOUNDER_MARK not in section:
            section,n=re.subn(r'<figure\b(?=[^>]*\bclass=[\'"]mnc-founder-photo[\'"])[^>]*>.*?</figure\s*>',lambda _:PORTRAITS,section,count=1,flags=re.I|re.S)
            if n!=1:raise ValueError('Original founder portrait not found; no changes made')
        return section
    source,n=re.subn(r'<section\b(?=[^>]*\bid=[\'"]founder[\'"])[^>]*>.*?</section\s*>',update_founder,source,count=1,flags=re.I|re.S)
    if n!=1:raise ValueError('Founder section not found; no changes made')
    source=re.sub(r'(<a\b[^>]*href=[\'"]#founder[\'"][^>]*>)FOUNDER(</a>)',r'\1ABOUT\2',source,flags=re.I)
    return source

def apply_v3(source):
    section=(BASE/'manual-library.html').read_text(encoding='utf-8')
    # Replace either the original tire preview or an earlier edition of this library.
    source,n=re.subn(r'<section\b(?=[^>]*\bid=[\'"](?:mnc-tire-stickers|technical-education)[\'"])[^>]*>.*?</section\s*>',lambda _:section.strip(),source,count=1,flags=re.I|re.S)
    if n!=1:raise ValueError('Product preview / technical education section not found; no changes made')
    if not re.search(r'href=[\'"]#technical-education[\'"]',source,re.I):
        source,n=re.subn(r'(<a\b[^>]*href=[\'"]#engineering[\'"][^>]*>ENGINEERING</a>)',r'\1<a href="#technical-education">TECHNICAL LIBRARY</a>',source,count=1,flags=re.I)
        if n!=1:raise ValueError('Engineering navigation anchor not found; no changes made')
    # The external viewer module is no longer needed unless other models exist.
    if not re.search(r'<model-viewer\b',source,re.I):
        source=re.sub(r'<script\b(?=[^>]*\bsrc=[\'"][^\'"]*model-viewer[^\'"]*\.js[\'"])[^>]*>.*?</script\s*>','',source,flags=re.I|re.S)
    return source

def transform(source):
    return apply_v3(apply_v2(apply_v1(source)))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('checkout',type=Path,help='Existing repository folder containing index.html');args=ap.parse_args();root=args.checkout.resolve();page=root/'index.html';original=page.read_text(encoding='utf-8');updated=transform(original)
    backup=root/'index.before-mnc-redesign.html.bak'
    if not backup.exists() and updated!=original:shutil.copy2(page,backup)
    (root/'assets').mkdir(exist_ok=True)
    for name in ['mnc-redesign.css','mnc-splash.css','mnc-splash.js','menoclone-motors-logo.webp','oneto-founder-01.webp','oneto-founder-02.webp','battery-charging-manual-cover.webp']:
        a,b=BASE/'assets'/name,root/'assets'/name
        if a.resolve()!=b.resolve():shutil.copy2(a,b)
    (root/'downloads').mkdir(exist_ok=True)
    name='MENOCLONE_MOTORS_Battery_Charging_Systems_2027.pdf'
    a,b=BASE/'downloads'/name,root/'downloads'/name
    if a.resolve()!=b.resolve():shutil.copy2(a,b)
    page.write_text(updated,encoding='utf-8');print('V3 applied. Commit index.html, the included assets, and the PDF; keep the backup local.')
if __name__=='__main__':main()
