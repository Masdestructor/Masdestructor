"""Fabrique les images du README de profil. Lancer : python generer.py (demande Pillow)"""
import base64, io, re
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps
R = Path(__file__).parent; A = R / 'assets'; SRC = R / 'sources'
FOND, CARTE, LIGNE = '#080B12', '#0D121C', '#1D2636'
BLANC, TEXTE, GRIS, GLACE = '#F4F7FD', '#B3BED2', '#7E8AA1', '#A9C4F5'
STYLE = "text{font-family:'Inter','Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif}@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def b64(img, fmt, **k):
    f = io.BytesIO(); img.save(f, fmt, **k); return f'data:image/{fmt.lower()};base64,' + base64.b64encode(f.getvalue()).decode()

def ecrire(nom, h, titre, css, defs, corps):
    (A / nom).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{h}" viewBox="0 0 1280 {h}" role="img" aria-label="{titre}">\n<style>{STYLE}{css}</style>\n<defs>{defs}</defs>\n{corps}\n</svg>\n', encoding='utf-8')

# Le logo : l'image du profil GitHub telle quelle. Le décor : son propre fond, agrandi et flouté.
logo = Image.open(SRC / 'avatar.png').convert('RGB')
decor = ImageOps.mirror(logo.crop((0, 60, 100, 400)).rotate(90, expand=True)).resize((640, 210)).filter(ImageFilter.GaussianBlur(14))
decor = ImageOps.colorize(ImageOps.autocontrast(decor.convert('L')), '#070A12', '#8FB4F2', mid='#1B2B4A')

# ---- Bannière
ecrire('banniere.svg', 420, 'Mas_destructor, infra et back-end chez Streamline Agency',
'.d{animation:d 24s ease-in-out infinite alternate;transform-origin:50% 50%}@keyframes d{from{transform:scale(1.05) translateX(-18px)}to{transform:scale(1.18) translateX(26px)}}',
f'''<clipPath id="c"><rect width="1280" height="420" rx="24"/></clipPath><clipPath id="l"><rect width="300" height="300" rx="30"/></clipPath>
<linearGradient id="v"><stop offset="0" stop-color="{FOND}" stop-opacity=".94"/><stop offset=".5" stop-color="{FOND}" stop-opacity=".66"/><stop offset="1" stop-color="{FOND}" stop-opacity=".12"/></linearGradient>
<linearGradient id="w" x2="0" y2="1"><stop offset=".45" stop-color="{FOND}" stop-opacity="0"/><stop offset="1" stop-color="{FOND}" stop-opacity=".9"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".5" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient>
<filter id="o" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="26"/></filter>''',
f'''<g clip-path="url(#c)"><rect width="1280" height="420" fill="{FOND}"/><image class="d" href="{b64(decor, 'JPEG', quality=88)}" width="1280" height="420" preserveAspectRatio="none"/>
<rect width="1280" height="420" fill="url(#v)"/><rect width="1280" height="420" fill="url(#w)"/>
<text x="76" y="150" font-size="17" font-weight="600" letter-spacing="3.5" fill="{GLACE}">INFRA &amp; BACK-END</text>
<text x="71" y="236" font-size="86" font-weight="750" letter-spacing="-3" fill="{BLANC}">Mas_destructor</text>
<text x="76" y="290" font-size="25" fill="{TEXTE}">Je fais tourner les serveurs de Streamline Agency.</text>
<rect x="908" y="84" width="300" height="300" rx="30" fill="#000" opacity=".75" filter="url(#o)"/>
<g transform="translate(908 60)"><g clip-path="url(#l)"><image href="{b64(logo, 'PNG', optimize=True)}" width="300" height="300"/></g><rect x=".75" y=".75" width="298.500" height="298.500" rx="29.500" fill="none" stroke="url(#b)" stroke-width="1.500"/></g></g>
<rect x="1" y="1" width="1278" height="418" rx="23" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width="1.500"/>''')

# ---- Chantiers : l'infra en grand, le reste à côté
def carte(x, y, w, h): return f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="22" fill="url(#k)" stroke="{LIGNE}" stroke-width="1.500"/>'
rack = ''
for i in range(4):
    y = i * 62
    rack += f'<g transform="translate(0 {y})"><rect width="416" height="50" rx="11" fill="#121927" stroke="#2B374D" stroke-width="1.500"/><circle class="s{i}" cx="26" cy="25" r="5" fill="{GLACE}"/><circle cx="44" cy="25" r="5" fill="#2B374D"/>' + ''.join(f'<rect x="{84+j*17}" y="15" width="9" height="20" rx="2.500" fill="#1E293C"/>' for j in range(12)) + f'<path d="M316 25H390" stroke="#2B374D" stroke-width="6" stroke-linecap="round"/><path class="q{i}" d="M316 25H390" stroke="{GLACE}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{(46,30,60,38)[i]} 200"/></g>'
IC = {'mail': '<rect x="2" y="5" width="28" height="22" rx="4"/><path d="M3 8l13 10L29 8"/>',
      'bot': '<rect x="3" y="10" width="26" height="18" rx="6"/><path d="M16 10V4M11 18.500v1M21 18.500v1"/>',
      'sako': '<rect x="2" y="4" width="8" height="24" rx="2.500"/><rect x="12" y="4" width="8" height="15" rx="2.500"/><rect x="22" y="4" width="8" height="20" rx="2.500"/>'}
c = carte(0, 0, 512, 560) + f'<g transform="translate(48 52)">{rack}</g><text x="48" y="392" font-size="36" font-weight="700" letter-spacing="-.5" fill="{BLANC}">Infra</text><text x="48" y="432" font-size="21" fill="{TEXTE}">Les serveurs, les sites, les sauvegardes,</text><text x="48" y="461" font-size="21" fill="{TEXTE}">et ce qui prévient quand ça casse.</text><text x="48" y="512" font-size="18" fill="{GRIS}">Proxmox · Linux · Docker · Plesk</text>'
for i, (ic, t, d, s) in enumerate([('mail', 'Webmail', "La messagerie de l'équipe, faite maison.", 'Laravel'), ('bot', 'Bots Discord', 'Les bots de nos communautés.', 'Node.js · discord.js'), ('sako', 'SAKO', 'Le suivi des projets et du parc informatique.', 'Laravel · Livewire')]):
    y = i * 192
    c += carte(536, y, 744, 176) + f'<rect x="572" y="{y+44}" width="88" height="88" rx="20" fill="#131B2A" stroke="#26324A" stroke-width="1.500"/><g transform="translate({616-22} {y+88-22}) scale(1.375)" fill="none" stroke="{GLACE}" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round">{IC[ic]}</g><text x="694" y="{y+72}" font-size="28" font-weight="700" letter-spacing="-.3" fill="{BLANC}">{t}</text><text x="694" y="{y+104}" font-size="21" fill="{TEXTE}">{d}</text><text x="694" y="{y+136}" font-size="18" fill="{GRIS}">{s}</text>'
css = ''.join(f'.s{i}{{animation:s {2.2+i*.7}s ease-in-out infinite}}.q{i}{{animation:q {5+i}s ease-in-out infinite alternate}}' for i in range(4)) + '@keyframes s{0%,100%{opacity:1}50%{opacity:.3}}@keyframes q{from{stroke-dashoffset:0}to{stroke-dashoffset:22}}'
DEG = f'<linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="#111826"/><stop offset="1" stop-color="#0A0E17"/></linearGradient>'
ecrire('chantiers.svg', 560, 'Infra, Webmail, Bots Discord, SAKO', css, DEG, c)

# ---- Technos
T = [('linux', 'Linux'), ('proxmox', 'Proxmox'), ('docker', 'Docker'), ('plesk', 'Plesk'), ('mariadb', 'MariaDB'), ('php', 'PHP'), ('laravel', 'Laravel'), ('livewire', 'Livewire'), ('nodedotjs', 'Node.js'), ('python', 'Python')]
c = ''
for i, (f, n) in enumerate(T):
    x, y = (i % 5) * 259, (i // 5) * 104
    d = re.search(r' d="([^"]+)"', (SRC / f'{f}.svg').read_text(encoding='utf-8')).group(1)
    c += f'<rect x="{x+1}" y="{y+1}" width="242" height="86" rx="18" fill="url(#k)" stroke="{LIGNE}" stroke-width="1.500"/><path transform="translate({x+30} {y+28}) scale(1.333)" d="{d}" fill="{GLACE}"/><text x="{x+82}" y="{y+52}" font-size="22" font-weight="600" fill="{BLANC}">{n}</text>'
ecrire('technos.svg', 192, ', '.join(n for _, n in T), '', DEG, c)
