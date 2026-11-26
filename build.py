#!/usr/bin/env python3
"""Build AMMGROUP Signature into dist/. Python 3.10+, Jinja2 only."""
from __future__ import annotations
import html
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
SRC = ROOT / 'src'
CONFIG = json.loads((ROOT / 'config.json').read_text(encoding='utf-8'))
URL = CONFIG['site_url'].strip().rstrip('/')
if URL and (urlparse(URL).scheme != 'https' or not urlparse(URL).netloc):
    raise ValueError('site_url doit être une URL publique HTTPS, ou une chaîne vide.')
ENV = Environment(loader=FileSystemLoader(SRC / 'templates'), autoescape=select_autoescape(['html', 'xml']))
PAGES = [
 ('home', '', 'Accueil', 'AMMGROUP — La chaleur de la qualité. Entreprise congolaise fondée le 27 juillet 2026 : solutions digitales, braise et engagements.', 'home.html'),
 ('about', 'le-groupe', 'Le groupe et son histoire', 'Découvrez AMMGROUP, fondée le 27 juillet 2026 par Arielle Mulobe Manga Manga, ses valeurs et ses activités.', 'about.html'),
 ('ceo', 'notre-pdg', 'Arielle Mulobe Manga Manga — PDG', "Découvrez le parcours d'Arielle Mulobe Manga Manga, PDG d'AMMGROUP, étudiante en génie logiciel à l'Université Nouveaux Horizons.", 'ceo.html'),
 ('branches', 'nos-activites', 'AMMGROUP Digital et Makala', 'Les deux pôles AMMGROUP : solutions numériques, applications web et mobiles, commercialisation de braise et de charbon de bois.', 'branches.html'),
 ('projects', 'realisations', 'Nos réalisations : EcoRose, ÉCOLE, Le Monde d’Arielle', 'Découvrez les projets numériques d’AMMGROUP, dont EcoRose, ÉCOLE, Le Monde d’Arielle et une application liée aux déchets.', 'projects.html'),
 ('partners', 'partenariats', 'Partenariat AMMGROUP et Wadoria', 'AMMGROUP collabore avec Wadoria, une plateforme indépendante de gestion des opérations de sécurité, sans en détenir la propriété.', 'partners.html'),
 ('impact', 'engagements', 'Octobre Rose et engagements', "Arielle Mulobe Manga Manga a participé à deux conférences Octobre Rose, au Collège l'Harmattan et lors d'une assemblée de femmes.", 'impact.html'),
 ('contact', 'contact', 'Contacter AMMGROUP', 'Contactez AMMGROUP pour vos demandes de solutions numériques, de braise, de charbon de bois et de partenariats.', 'contact.html'),
 ('thanks', 'merci', 'Merci pour votre message', 'Votre message au formulaire AMMGROUP a été transmis.', 'thanks.html')
]

def make_schema(page: str, title: str):
    org = {
      '@context':'https://schema.org', '@type':'Organization', 'name':'AMMGROUP',
      'description':'Entreprise congolaise active dans les solutions numériques et la commercialisation de braise et charbon de bois.',
      'foundingDate':'2026-07-27', 'founder':{'@type':'Person','name':CONFIG['ceo_name']},
      'slogan':CONFIG['tagline'], 'address': {'@type':'PostalAddress','addressLocality':CONFIG['city'], 'addressCountry':'CD'}
    }
    if URL:
        org['url']=URL+'/'; org['logo']=URL+'/assets/img/logo-ammgroup.webp'
    same=[CONFIG.get(k,'') for k in ('facebook','instagram','linkedin','tiktok','youtube')]
    if any(same):org['sameAs']=[a for a in same if a]
    if CONFIG['email']:org['email']=CONFIG['email']
    if CONFIG['phone']:org['telephone']=CONFIG['phone']
    if page=='ceo':
        person={'@context':'https://schema.org','@type':'Person','name':CONFIG['ceo_name'],
            'jobTitle':'Présidente-directrice générale', 'worksFor':{'@type':'Organization','name':'AMMGROUP'},
            'alumniOf':{'@type':'CollegeOrUniversity','name':CONFIG['university']}}
        if URL: person['url']=URL+'/notre-pdg/'
        return {'@graph':[org,person]}
    if page=='home':return org
    return {'@context':'https://schema.org','@type':'WebPage','name':title, **({'url':URL+'/' } if page=='home' and URL else {})}

if DIST.exists():shutil.rmtree(DIST)
DIST.mkdir(parents=True)
shutil.copytree(SRC/'assets', DIST/'assets')
for page, slug, title, description, template in PAGES:
    dest = (DIST/slug if slug else DIST)
    dest.mkdir(parents=True,exist_ok=True)
    full_url = URL + ('/'+slug+'/' if slug else '/') if URL else ''
    doc = ENV.get_template(template).render(page=page, config=CONFIG, title=title, description=description,
            full_url=full_url, schema=json.dumps(make_schema(page,title),ensure_ascii=False).replace('</', r'<\/'))
    (dest/'index.html').write_text(doc,encoding='utf-8')
# PWA
manifest={
    'name':'AMMGROUP — La chaleur de la qualité','short_name':'AMMGROUP','description':'Site officiel d’AMMGROUP',
    'lang':'fr-CD','start_url':'/','scope':'/','display':'standalone','background_color':'#101216','theme_color':'#101216',
    'icons':[{'src':'/assets/img/icon-192.png','sizes':'192x192','type':'image/png','purpose':'any maskable'},
             {'src':'/assets/img/icon-512.png','sizes':'512x512','type':'image/png','purpose':'any maskable'}]
}
(DIST/'manifest.webmanifest').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
shutil.copy2(SRC/'sw.js', DIST/'sw.js')
(DIST/'robots.txt').write_text('User-agent: *\nAllow: /\n'+(f'Sitemap: {URL}/sitemap.xml\n' if URL else ''),encoding='utf-8')
if URL:
    urls='\n'.join('  <url><loc>'+html.escape(URL+('/'+slug+'/' if slug else '/'))+'</loc></url>' for _,slug,*_ in PAGES if slug!='merci')
    (DIST/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'\n</urlset>\n',encoding='utf-8')
(DIST/'offline.html').write_text('''<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hors connexion | AMMGROUP</title><style>body{background:#111216;color:white;font:18px system-ui;display:grid;place-content:center;min-height:80vh;text-align:center;padding:25px}h1{color:#cda24f}a{color:#e6c782}</style><h1>AMMGROUP</h1><p>Vous êtes hors connexion. Les pages déjà visitées peuvent rester accessibles.</p><a href="/">Réessayer</a></html>''',encoding='utf-8')
(DIST/'404.html').write_text('''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page introuvable | AMMGROUP</title><style>body{background:#101216;color:white;font:18px system-ui;display:grid;place-content:center;min-height:80vh;text-align:center;padding:25px}a{color:#e5ba62}</style><h1>404 — Page introuvable</h1><p>Cette page n'est pas disponible.</p><a href="/">Retour à l'accueil</a></html>''',encoding='utf-8')
# Netlify headers; non-blocking on Apache
(DIST/'_headers').write_text('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Cross-Origin-Resource-Policy: same-origin

/assets/img/*
  Cache-Control: public, max-age=604800
''',encoding='utf-8')
print(f'OK : {len(PAGES)} pages générées dans {DIST}')
print('Domaine public :', URL or 'À CONFIGURER dans config.json, puis relancer build.py')
