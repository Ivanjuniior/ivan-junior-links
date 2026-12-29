# -*- coding: utf-8 -*-
"""Gera a edição do site (pt-BR na raiz, en em /en/) a partir de tools/site_data.py.
Textos sem tradução usam o português e exibem aviso na página em inglês."""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import site_data as D

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://ivanjr.eti.br'
VERSION = '20261229-jornal'
PARTIAL = {'flag': False}
SEARCH = {'pt': [], 'en': []}

PATHS = {'home': 'index.html', 'sobre': 'sobre.html', 'trabalho': 'trabalho.html', 'academico': 'academico.html',
         'projetos': 'projetos.html', 'laboratorio': 'laboratorio.html', 'conquistas': 'conquistas.html',
         'curriculo': 'curriculo.html', 'galeria': 'galeria.html', 'github': 'github.html',
         'contato': 'contato.html', '404': '404.html'}

UI = {
 'pt': dict(lang='pt-BR', other='English', other_code='EN', skip='Pular para o conteúdo', menu='Menu',
            theme='Alternar tema', search='Buscar', top='Voltar ao topo ↑', footer='Feito com curiosidade e código.',
            contact='Contato', cv='Currículo', print='Imprimir / salvar em PDF', back_p='← Todos os projetos',
            back_l='← Todas as notas', notice='Esta página ainda está em português. A versão completa em inglês está em andamento.',
            read_pt='Ler em português ↗', status='Situação', more='Ler →', lattes='Currículo Lattes',
            nav=[('trabalho', 'Trabalho'), ('academico', 'Acadêmico'), ('projetos', 'Projetos'),
                 ('laboratorio', 'Laboratório'), ('conquistas', 'Conquistas'), ('sobre', 'Perfil')],
            search_ph='Buscar projetos, artigos, tecnologias…', close='Fechar',
            err='Página não encontrada', err_text='O endereço pode ter mudado ou não existir.'),
 'en': dict(lang='en', other='Português', other_code='PT', skip='Skip to content', menu='Menu',
            theme='Toggle theme', search='Search', top='Back to top ↑', footer='Built with curiosity and code.',
            contact='Contact', cv='Résumé', print='Print / save as PDF', back_p='← All projects',
            back_l='← All notes', notice='This page is still in Portuguese. The full English version is in progress.',
            read_pt='Read in Portuguese ↗', status='Status', more='Read →', lattes='Lattes CV',
            nav=[('trabalho', 'Work'), ('academico', 'Academic'), ('projetos', 'Projects'),
                 ('laboratorio', 'Lab'), ('conquistas', 'Awards'), ('sobre', 'Profile')],
            search_ph='Search projects, papers, technologies…', close='Close',
            err='Page not found', err_text='The address may have changed or may not exist.'),
}

DATE = {'pt': 'Segunda-feira, 28 de dezembro de 2026', 'en': 'Monday, December 28, 2026'}
EDITION = {'pt': 'Edição nº 1 · Bahia, Brasil', 'en': 'Edition No. 1 · Bahia, Brazil'}
TAGLINE = {'pt': 'Boletim de redes, pesquisa e robótica', 'en': 'A bulletin on networks, research and robotics'}


def esc(s):
    return html.escape(str(s), quote=True)


def tx(t, lang):
    if t is None:
        return ''
    if isinstance(t, str):
        return esc(t)
    if lang == 'en':
        if t.get('en'):
            return esc(t['en'])
        PARTIAL['flag'] = True
    return esc(t['pt'])


def rawt(t, lang):
    """Texto sem escape (para trechos usados em atributos já tratados)."""
    if lang == 'en' and t.get('en'):
        return t['en']
    if lang == 'en':
        PARTIAL['flag'] = True
    return t['pt']


def U(key, lang, cur, frag=''):
    if key.startswith('project:'):
        base = f"projetos/{key.split(':', 1)[1]}.html"
    elif key.startswith('article:'):
        base = f"laboratorio/{key.split(':', 1)[1]}.html"
    else:
        base = PATHS[key]
    if lang == 'en':
        base = 'en/' + base
    return os.path.relpath(base, os.path.dirname(cur) or '.') + frag


def shell(lang, cur, active, title, desc, body, extra=''):
    L = UI[lang]
    root = '../' * cur.count('/')
    pt_cur = cur[3:] if cur.startswith('en/') else cur
    alt = os.path.relpath(pt_cur if lang == 'en' else 'en/' + cur, os.path.dirname(cur) or '.')
    base = pt_cur[:-len('index.html')] if pt_cur.endswith('index.html') else pt_cur
    canonical = f"{SITE}/" + ('en/' if lang == 'en' else '') + base
    nav = ''.join(f'<a href="{U(k, lang, cur)}"' + (' aria-current="page"' if k == active else '') + f'>{esc(v)}</a>'
                  for k, v in L['nav'])
    note = ''
    if PARTIAL['flag'] and lang == 'en':
        note = (f'<div class="wrap notice-wrap"><p class="notice">{esc(L["notice"])} '
                f'<a href="{alt}">{esc(L["read_pt"])}</a></p></div>')
    search_items = ','.join(json.dumps(e, ensure_ascii=False) for e in SEARCH[lang])
    return f'''<!doctype html>
<html lang="{L['lang']}" data-root="{root}" data-alt="{alt}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f5f0e6">
<script>document.documentElement.classList.add('js')</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}"><meta name="author" content="Ivan Junior"><meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}/{base}"><link rel="alternate" hreflang="en" href="{SITE}/en/{base}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,700&family=Source+Serif+4:ital,wght@0,400;0,600;1,400&family=Libre+Franklin:wght@500;600;700;800&display=swap">
<link rel="stylesheet" href="{root}assets/css/style.css?v={VERSION}">
</head>
<body class="sec-{active}">
<a class="skip" href="#main">{esc(L['skip'])}</a>
<div class="utility"><div class="wrap">
  <span>{esc(DATE[lang])}</span>
  <nav aria-label="Expediente">
    <a href="{U('curriculo', lang, cur)}">{esc(L['cv'])}</a>
    <a href="{U('contato', lang, cur)}">{esc(L['contact'])}</a>
  </nav>
  <div class="tools">
    <a class="lang-pill" href="{alt}" hreflang="{'en' if lang == 'pt' else 'pt-BR'}">{esc(L['other_code'])}</a>
    <button class="ibtn" type="button" data-search aria-label="{esc(L['search'])}"><span>⌘K</span></button>
    <button class="ibtn" type="button" data-theme aria-label="{esc(L['theme'])}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4m11.4-11.4 1.4-1.4"/></svg></button>
    <button class="ibtn menu-btn" type="button" aria-expanded="false" aria-controls="mnav">{esc(L['menu'])}</button>
  </div>
</div></div>
<header class="masthead"><div class="edition wrap"><span>{esc(EDITION[lang])}</span><span>{esc(TAGLINE[lang])}</span></div>
  <a class="title" href="{U('home', lang, cur)}">Ivan Junior<span>.</span></a>
</header>
<nav class="cadernos" aria-label="Cadernos"><div class="wrap">{nav}</div></nav>
<nav id="mnav" class="mobile-nav" aria-label="Menu"><div class="wrap" style="display:flex;flex-direction:column">{nav}<a href="{U('curriculo', lang, cur)}">{esc(L['cv'])}</a><a href="{U('contato', lang, cur)}">{esc(L['contact'])}</a></div></nav>
<main id="main">
{note}
{body}
</main>
<footer class="expediente"><div class="wrap">
  <div class="exp-grid">
    <div><h2>Ivan Junior<span>.</span></h2><p class="muted">{tx(D.PROFILE['role'], lang)} · {tx(D.PROFILE['place'], lang)}</p></div>
    <div><span class="label">{'Cadernos' if lang=='pt' else 'Sections'}</span><ul>
      {''.join(f'<li><a href="{U(k, lang, cur)}">{esc(v)}</a></li>' for k, v in L['nav'])}
      <li><a href="{U('galeria', lang, cur)}">{'Galeria' if lang=='pt' else 'Gallery'}</a></li>
      <li><a href="{U('github', lang, cur)}">GitHub</a></li></ul></div>
    <div><span class="label">{'Contatos' if lang=='pt' else 'Contacts'}</span><ul>
      <li><a href="mailto:contato@ivanjr.eti.br">contato@ivanjr.eti.br</a></li>
      <li><a href="{D.PROFILE['linkedin']}" target="_blank" rel="noopener">LinkedIn ↗</a></li>
      <li><a href="{D.PROFILE['lattes']}" target="_blank" rel="noopener">{esc(L['lattes'])} ↗</a></li>
      <li><a href="{U('contato', lang, cur)}">{esc(L['contact'])} →</a></li></ul></div>
  </div>
  <div class="exp-bottom"><span>© <span data-year>2026</span> Ivan Junior</span><span>{esc(L['footer'])}</span><a href="#top">{esc(L['top'])}</a></div>
</div></footer>
<dialog class="search" aria-label="{esc(L['search'])}">
  <div class="search-box">
    <div class="search-top"><input type="search" class="search-input" placeholder="{esc(L['search_ph'])}" aria-label="{esc(L['search'])}"><button type="button" class="ibtn" data-close>Esc</button></div>
    <ul class="search-results" role="listbox"></ul>
  </div>
</dialog>
<script>window.SEARCH=[{search_items}];</script>
{extra}
<script src="{root}assets/js/main.js?v={VERSION}"></script>
</body>
</html>
'''


def caderno_head(kicker, title, dek):
    d = f'<p class="dek">{dek}</p>' if dek else ''
    return (f'<header class="caderno-head"><div class="wrap"><p class="kicker">{kicker}</p>'
            f'<h1>{title}</h1>{d}</div></header>')


def section_title(title, extra=''):
    return f'<div class="section-title"><h2>{title}</h2>{extra}</div>'


# ---------- Capa ----------
def page_home(lang, cur):
    L = UI[lang]
    P = D.PROFILE
    aw = D.AWARDS[0]
    lead_title = ('2º lugar na Grécia, na Minoan RobotSports' if lang == 'pt'
                  else '2nd place in Greece at the Minoan RobotSports Competition')
    lead_dek = tx(aw['team'], lang)
    contents = [
        ('trabalho', 'Trabalho' if lang == 'pt' else 'Work',
         'Redes e telecomunicações na CR Telecom, desde 2014.' if lang == 'pt' else 'Networks and telecommunications at CR Telecom, since 2014.'),
        ('academico', 'Acadêmico' if lang == 'pt' else 'Academic',
         'Pesquisa Aquamind, artigos em anais e formação.' if lang == 'pt' else 'Aquamind research, papers in proceedings and education.'),
        ('projetos', 'Projetos' if lang == 'pt' else 'Projects',
         'Estudos de caso em IoT, visão computacional e robótica.' if lang == 'pt' else 'Case studies in IoT, computer vision and robotics.'),
        ('laboratorio', 'Laboratório' if lang == 'pt' else 'Lab',
         'Notas de bancada sobre hardware, sensores e controle.' if lang == 'pt' else 'Bench notes on hardware, sensors and control.'),
    ]
    idx = ''.join(f'<li><b>{esc(t)}</b><span>{esc(d)}</span></li>' for k, t, d in [(c[0], c[1], c[2]) for c in contents])
    idx = ''.join(f'<li><a href="{U(k, lang, cur)}"><b>{esc(t)}</b></a><span>{esc(d)}</span></li>' for k, t, d in contents)
    ticker_items = [
        ('conquistas', 'Huawei ICT: 2º lugar com o Percepta' if lang == 'pt' else 'Huawei ICT: 2nd place with Percepta'),
        ('academico', 'Aquamind: IA e controle de irrigação' if lang == 'pt' else 'Aquamind: AI and irrigation control'),
        ('conquistas', 'ERBASE 2026: 1º lugar no seguidor de linha' if lang == 'pt' else 'ERBASE 2026: 1st place in line following'),
        ('conquistas', 'RoboSummit 2026: quatro troféus' if lang == 'pt' else 'RoboSummit 2026: four trophies'),
        ('academico', 'FARMER: anais da UFRB, 2026' if lang == 'pt' else 'FARMER: UFRB proceedings, 2026'),
    ]
    ticker = ''.join(f'<a href="{U(k, lang, cur)}">{esc(t)}</a>' for k, t in ticker_items)
    trab = D.EXPERIENCE[0]
    vend = ''.join(
        f'<li class="{"major" if m else ""}"><b>{esc(n)}</b><span>{esc(L["status"]) if False else ("Uso frequente" if m and lang=="pt" else ("Frequent use" if m else ("Também" if lang=="pt" else "Also")))}</span></li>'
        for n, m, _ in D.VENDORS[:4] + [v for v in D.VENDORS[4:]][:0])
    res = D.RESEARCH
    pct = D.PROFILE['summary']
    summary_first = rawt(pct, lang).split('. ')[0] + '.'
    pj = [p for p in D.PROJECTS if p['slug'] == 'percepta'][0]
    pj_thumb = (f'<div class="thumb"><img src="{esc(pj["image"])}" alt="{tx(pj["image_alt"], lang)}" loading="lazy"></div>'
                if pj.get('image') else '<div class="thumb empty"></div>')
    honor = ''.join(
        f'<li><span class="n">{i+1:02d}</span><div><a href="{U("conquistas", lang, cur)}">{tx(a["event"], lang)}</a>'
        f'<p>{tx(a["place"], lang)} · {tx(a["tag"], lang)}</p></div></li>'
        for i, a in enumerate(D.AWARDS[:3]))
    notes = ''.join(
        f'<li><span class="n">{i+1:02d}</span><div><a href="{U("article:" + a["slug"], lang, cur)}">{tx(a["title"], lang)}</a>'
        f'<p>{tx(a["summary"], lang)}</p></div></li>'
        for i, a in enumerate(D.ARTICLES))
    return f'''
<section class="front"><div class="wrap">
  <div class="front-grid">
    <article class="lead">
      <p class="kicker">{'Destaque internacional' if lang=='pt' else 'International highlight'}</p>
      <h1><a href="{U('conquistas', lang, cur)}">{esc(lead_title)}</a></h1>
      <p class="dek">{lead_dek}</p>
      <p class="byline">{'Por Ivan Junior · Equipe EngreBot' if lang=='pt' else 'By Ivan Junior · EngreBot team'}</p>
      <p class="lead-cta"><a class="more-link" href="{U('conquistas', lang, cur)}">{'Ver o quadro de honra' if lang=='pt' else 'See the honours board'} →</a></p>
      <div class="lead-more">
        <article class="story">
          <p class="kicker">{'Laboratório' if lang=='pt' else 'Lab'}</p>
          <h3><a href="{U('article:seguidor-de-linha', lang, cur)}">{tx(D.ARTICLES[2]['title'], lang)}</a></h3>
          <p class="dek">{tx(D.ARTICLES[2]['summary'], lang)}</p>
        </article>
        <article class="story">
          <p class="kicker">{'Acadêmico · anais' if lang=='pt' else 'Academic · proceedings'}</p>
          <h3><a href="{U('academico', lang, cur)}">{tx(D.PAPERS[0]['title'], lang)}</a></h3>
          <p class="dek">{tx(D.PAPERS[0]['text'], lang)}</p>
        </article>
      </div>
    </article>
    <aside class="side-box">
      <h2>{'Nesta edição' if lang=='pt' else 'In this issue'}</h2>
      <ol>{''.join(f'<li><a href="{U(k, lang, cur)}"><b>{esc(t)}</b></a><span>{esc(d)}</span></li>' for k, t, d in contents)}</ol>
    </aside>
  </div>
  <div class="ticker"><span class="label">{'Últimas' if lang=='pt' else 'Latest'}</span>{ticker}</div>
</div></section>

<section class="section"><div class="wrap">
  {section_title(('Cadernos em destaque' if lang=='pt' else 'Featured sections'))}
  <div class="cols3">
    <article class="story">
      <p class="kicker">{'Trabalho' if lang=='pt' else 'Work'}</p>
      <h3><a href="{U('trabalho', lang, cur)}">{'Redes e telecomunicações, com fabricantes do dia a dia' if lang=='pt' else 'Networks and telecommunications, with the vendors I use daily'}</a></h3>
      <p class="dek">{tx(trab['role'], lang)} · {esc(trab['org'])}</p>
      <ul class="vendor-ledger">{''.join(f'<li class="{"major" if m else ""}"><b>{esc(n)}</b><span>{("Uso frequente" if lang=="pt" else "Frequent use") if m else ""}</span></li>' for n, m, _ in D.VENDORS[:4])}</ul>
      <a class="more-link" href="{U('trabalho', lang, cur)}">{'Caderno de trabalho' if lang=='pt' else 'Work section'} →</a>
    </article>
    <article class="story">
      <p class="kicker">{'Acadêmico' if lang=='pt' else 'Academic'}</p>
      <h3><a href="{U('academico', lang, cur)}">{'Pesquisa aplicada em IA e controle de irrigação' if lang=='pt' else 'Applied research in AI and irrigation control'}</a></h3>
      <ul class="story-list">{''.join(f'<li><a href="{U("academico", lang, cur)}">{tx(r["title"], lang)}</a><span>{tx(r["period"], lang)}</span></li>' for r in res)}</ul>
      <a class="more-link" href="{U('academico', lang, cur)}">{'Caderno acadêmico' if lang=='pt' else 'Academic section'} →</a>
    </article>
    <article class="story">
      <p class="kicker">{'Projetos' if lang=='pt' else 'Projects'}</p>
      {pj_thumb}
      <h3><a href="{U('project:percepta', lang, cur)}">{tx(pj['title'], lang)}</a></h3>
      <p class="dek">{tx(pj['summary'], lang)}</p>
      <a class="more-link" href="{U('project:percepta', lang, cur)}">{'Ler o estudo' if lang=='pt' else 'Read the case study'} →</a>
    </article>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <blockquote class="pullquote">“{summary_first}”</blockquote>
  <p class="byline">{'Do perfil profissional' if lang=='pt' else 'From the professional profile'}</p>
</div></section>

<section class="section"><div class="wrap cols2">
  <div>
    {section_title('Notas de bancada' if lang=='pt' else 'Bench notes', f'<a class="more-link" href="{U("laboratorio", lang, cur)}">{"Todas as notas" if lang=="pt" else "All notes"} →</a>')}
    <ol class="notes">{notes}</ol>
  </div>
  <div>
    {section_title('Quadro de honra' if lang=='pt' else 'Honours board', f'<a class="more-link" href="{U("conquistas", lang, cur)}">{"Ver tudo" if lang=="pt" else "See all"} →</a>')}
    <ol class="notes">{honor}</ol>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="grid-main">
    <div>
      <p class="kicker">{'Sobre' if lang=='pt' else 'About'}</p>
      <h2>{'Quem escreve esta edição' if lang=='pt' else 'Who writes this issue'}</h2>
      <p class="dek" style="font-style:normal">{tx(P['summary'], lang)}</p>
    </div>
    <aside>
      <p class="kicker">{'Continue lendo' if lang=='pt' else 'Keep reading'}</p>
      <ul class="story-list">
        <li><a href="{U('sobre', lang, cur)}">{'Perfil e cronologia' if lang=='pt' else 'Profile and timeline'}</a><span>{'Trajetória, formação e idiomas' if lang=='pt' else 'Path, education and languages'}</span></li>
        <li><a href="{U('curriculo', lang, cur)}">{'Currículo para impressão' if lang=='pt' else 'Printable résumé'}</a><span>{'Versão completa, em PDF' if lang=='pt' else 'Full version, as PDF'}</span></li>
        <li><a href="{U('contato', lang, cur)}">{'Contato' if lang=='pt' else 'Contact'}</a><span>{'E-mail, GitHub, LinkedIn e Lattes' if lang=='pt' else 'Email, GitHub, LinkedIn and Lattes'}</span></li>
      </ul>
    </aside>
  </div>
</div></section>
'''


# ---------- Cadernos ----------
def page_trabalho(lang, cur):
    L = UI[lang]
    feats = ''
    for e in D.EXPERIENCE:
        items = ''.join(f'<li>{tx(i, lang)}</li>' for i in e['items'])
        feats += (f'<article class="feature"><p class="kicker">{tx(e["period"], lang)} · {tx(e["kind"], lang)}</p>'
                  f'<h2>{esc(e["org"])}</h2><p class="role">{tx(e["role"], lang)}</p><ul>{items}</ul></article>')
    certs = ''.join(f'<tr><td class="num">{esc(y)}</td><td>{esc(h)}</td><td>{tx(c, lang)}</td><td>{esc(o)}</td></tr>'
                    for y, h, c, o in D.CERTIFICATIONS)
    vend = ''.join(
        f'<tr><th scope="row">{esc(n)}</th><td>{"<span class=\"dot-major\"></span>" if m else ""}</td><td>{tx(t, lang)}</td></tr>'
        for n, m, t in D.VENDORS)
    skills = ''.join(
        f'<div><h3>{tx(t, lang)}</h3><ul>{"".join(f"<li>{esc(c)}</li>" for c in items)}</ul></div>'
        for t, items in D.SKILL_GROUPS)
    cert_head = ('Ano', 'Carga', 'Curso', 'Instituição') if lang == 'pt' else ('Year', 'Hours', 'Course', 'Institution')
    vend_head = ('Fabricante', 'Freq.', 'Atuação') if lang == 'pt' else ('Vendor', 'Freq.', 'Scope')
    return caderno_head(('Caderno · Trabalho' if lang == 'pt' else 'Section · Work'),
                        ('Redes, equipamentos e certificações' if lang == 'pt' else 'Networks, equipment and certifications'),
                        ('O que faço no dia a dia profissional, com as ferramentas e os fabricantes que mais uso.' if lang == 'pt'
                         else 'What I do day to day at work, with the tools and vendors I use most.')) + f'''
<section class="section"><div class="wrap grid-main">
  <div>
    {section_title('Experiência' if lang=='pt' else 'Experience')}
    {feats}
    {section_title('Certificações' if lang=='pt' else 'Certifications')}
    <div class="table-wrap"><table class="quadro"><thead><tr><th>{cert_head[0]}</th><th>{cert_head[1]}</th><th>{cert_head[2]}</th><th>{cert_head[3]}</th></tr></thead><tbody>{certs}</tbody></table></div>
    <p class="source">{'Cursos e cargas horárias transcritos do Currículo Lattes exportado em 14/11/2026. Esta página não substitui os certificados originais.' if lang=='pt' else 'Course titles and hours transcribed from the Lattes CV exported on 14/11/2026. This page does not replace the original certificates.'}</p>
  </div>
  <aside>
    {section_title('Fabricantes' if lang=='pt' else 'Vendors')}
    <div class="table-wrap"><table class="quadro"><thead><tr><th>{vend_head[0]}</th><th>{vend_head[1]}</th><th>{vend_head[2]}</th></tr></thead><tbody>{vend}</tbody></table></div>
    <p class="legend"><span class="dot-major"></span> {'Uso frequente' if lang=='pt' else 'Frequent use'}</p>
  </aside>
</div></section>
<section class="section"><div class="wrap">
  {section_title('Conhecimentos' if lang=='pt' else 'Skills')}
  <div class="skill-cols">{skills}</div>
</div></section>
'''


def page_academico(lang, cur):
    res = ''.join(
        f'<article class="feature"><p class="kicker">{tx(r["period"], lang)}</p><h3>{tx(r["title"], lang)}</h3><p>{tx(r["text"], lang)}</p></article>'
        for r in D.RESEARCH)
    papers = ''.join(
        f'<article class="feature"><p class="kicker">{esc(p["year"])} · {tx(p["kind"], lang)}</p><h3>{tx(p["title"], lang)}</h3><p>{tx(p["text"], lang)}</p></article>'
        for p in D.PAPERS)
    edu = ''.join(
        f'<li><span class="d">{tx(e["period"], lang)}</span><div><b>{tx(e["title"], lang)}</b><br><span class="muted">{tx(e["org"], lang)}</span>'
        + (f'<p class="muted small">{tx(e["note"], lang)}</p>' if e.get('note') else '') + '</div></li>' for e in D.EDUCATION)
    roles = ''.join(
        f'<li><span class="d">{tx(a["period"], lang)}</span><div><b>{tx(a["title"], lang)}</b><br><span class="muted small">{tx(a["kind"], lang)}</span><p class="muted small">{tx(a["text"], lang)}</p></div></li>'
        for a in D.ACADEMIC_ROLES)
    pres = ''.join(f'<li><span class="d">{esc(y)}</span><div>{tx(t, lang)}</div></li>' for y, t in D.PRESENTATIONS)
    tech = ''.join(f'<li><span class="d">{esc(y)}</span><div>{tx(t, lang)}</div></li>' for y, t in D.TECHNICAL_PROD)
    ev = ''.join(f'<li><span class="d">{esc(y)}</span><div>{tx(t, lang)}</div></li>' for y, t in D.EVENTS)
    return caderno_head(('Caderno · Acadêmico' if lang == 'pt' else 'Section · Academic'),
                        ('Pesquisa, formação e produção' if lang == 'pt' else 'Research, education and output'),
                        ('Projetos de pesquisa no IFBA, publicações em anais, apresentações e formação.' if lang == 'pt'
                         else 'IFBA research projects, papers in proceedings, presentations and education.')) + f'''
<section class="section"><div class="wrap">
  {section_title('Pesquisa Aquamind' if lang=='pt' else 'Aquamind research')}
  <div class="cols2">{res}</div>
  <p class="source"><a href="{D.PROFILE['lattes']}" target="_blank" rel="noopener">{esc(UI[lang]['lattes'])} ↗</a></p>
</div></section>
<section class="section"><div class="wrap">
  {section_title('Publicações em anais' if lang=='pt' else 'Papers in proceedings')}
  <div class="cols2">{papers}</div>
</div></section>
<section class="section"><div class="wrap cols2">
  <div>{section_title('Formação' if lang=='pt' else 'Education')}<ul class="dateline-list">{edu}</ul></div>
  <div>{section_title('Atuação acadêmica' if lang=='pt' else 'Academic activity')}<ul class="dateline-list">{roles}</ul></div>
</div></section>
<section class="section"><div class="wrap cols2">
  <div>{section_title('Apresentações' if lang=='pt' else 'Presentations')}<ul class="dateline-list">{pres}</ul></div>
  <div>
    {section_title('Produção técnica' if lang=='pt' else 'Technical output')}<ul class="dateline-list">{tech}</ul>
    {section_title('Eventos' if lang=='pt' else 'Events')}<ul class="dateline-list">{ev}</ul>
  </div>
</div></section>
'''


def page_projetos(lang, cur):
    cards = ''
    for p in D.PROJECTS:
        thumb = (f'<div class="thumb"><img src="{esc(p["image"])}" alt="{tx(p["image_alt"], lang)}" loading="lazy"></div>'
                 if p.get('image') else '<div class="thumb empty"></div>')
        cards += (f'<article>{thumb}<p class="kicker">{tx(p["tag"], lang)}</p><h3><a href="{U("project:" + p["slug"], lang, cur)}">{tx(p["title"], lang)}</a></h3>'
                  f'<p class="dek" style="font-size:1rem">{tx(p["summary"], lang)}</p>'
                  f'<a class="more-link" href="{U("project:" + p["slug"], lang, cur)}">{esc(UI[lang]["more"])}</a></article>')
    return caderno_head(('Caderno · Projetos' if lang == 'pt' else 'Section · Projects'),
                        ('Estudos de caso' if lang == 'pt' else 'Case studies'),
                        ('Hardware, software e infraestrutura. Cada estudo reúne objetivo, tecnologias e aprendizados.' if lang == 'pt'
                         else 'Hardware, software and infrastructure. Each study covers goals, technologies and lessons learned.')) + f'''
<section class="section"><div class="wrap"><div class="proj-grid">{cards}</div></div></section>
'''


def article_page(lang, cur, kind, a):
    L = UI[lang]
    back = U('projetos' if kind == 'project' else 'laboratorio', lang, cur)
    back_label = L['back_p'] if kind == 'project' else L['back_l']
    secs = ''
    for i, (h, b) in enumerate(a['sections']):
        cls = ' class="drop"' if i == 0 else ''
        secs += f'<h2 class="section-h">{tx(h, lang)}</h2><p{cls}>{tx(b, lang)}</p>'
    cover = ''
    if a.get('image'):
        cover = (f'<figure class="figure"><img src="{esc(a["image"])}" alt="{tx(a["image_alt"], lang)}" loading="lazy">'
                 f'<figcaption>{tx(a["image_alt"], lang)}</figcaption></figure>')
    tags = ''
    if kind == 'project':
        tags = '<div class="tags">' + ''.join(f'<span class="tag">{esc(t)}</span>' for t in a['tech']) + '</div>'
        links = ''.join(f'<p><a href="{u}" target="_blank" rel="noopener">{tx(t, lang)} ↗</a></p>' for t, u in a['links'])
        meta = (f'<dl><div><dt>{"Tecnologias" if lang=="pt" else "Technologies"}</dt><dd>{tags}</dd></div>'
                f'<div><dt>{L["status"]}</dt><dd>{tx(D.PROJECT_STATUS, lang)}</dd></div></dl>{links}')
        dek = tx(a['summary'], lang)
        label = tx(a['tag'], lang)
        ttl = tx(a['title'], lang)
    else:
        meta = (f'<dl><div><dt>{L["status"]}</dt><dd>{tx(D.ARTICLE_STATUS, lang)}</dd></div></dl>')
        dek = tx(a['summary'], lang)
        label = tx(a['kicker'], lang)
        ttl = tx(a['title'], lang)
    byline = ('Projeto · IFBA Campus Santo Amaro' if kind == 'project' else 'Nota de bancada') if lang == 'pt' else \
             ('Project · IFBA Santo Amaro Campus' if kind == 'project' else 'Bench note')
    return f'''
<header class="article-head"><div class="wrap">
  <a class="back" href="{back}">{esc(back_label)}</a>
  <p class="kicker">{label}</p>
  <h1>{ttl}</h1>
  <p class="dek">{dek}</p>
  <p class="byline">{esc(byline)} · {'Por Ivan Junior' if lang=='pt' else 'By Ivan Junior'}</p>
</div></header>
<section class="section" style="padding-top:0"><div class="wrap article-body">
  <div class="article-text">{cover}{secs}</div>
  <aside class="fact-box"><h2>{'Ficha' if lang=='pt' else 'Fact sheet'}</h2>{meta}</aside>
</div></section>
'''


def page_laboratorio(lang, cur):
    items = ''.join(
        f'<li><span class="n">{i+1:02d}</span><div><p class="kicker" style="margin:0 0 6px">{tx(a["kicker"], lang)}</p>'
        f'<a href="{U("article:" + a["slug"], lang, cur)}">{tx(a["title"], lang)}</a><p>{tx(a["summary"], lang)}</p></div></li>'
        for i, a in enumerate(D.ARTICLES))
    return caderno_head(('Caderno · Laboratório' if lang == 'pt' else 'Section · Lab'),
                        ('Notas de bancada' if lang == 'pt' else 'Bench notes'),
                        ('Anotações sobre o que funcionou, o que falhou e o que aprendi nas bancadas.' if lang == 'pt'
                         else 'Notes on what worked, what failed and what I learned at the bench.')) + f'''
<section class="section"><div class="wrap"><ol class="notes" style="max-width:820px">{items}</ol></div></section>
'''


def page_conquistas(lang, cur):
    rows = ''
    for a in D.AWARDS:
        link = (f'<a class="more-link" href="{a["link"]}" target="_blank" rel="noopener">'
                f'{"Publicação institucional do IFBA" if lang=="pt" else "IFBA institutional publication"} ↗</a>') if a.get('link') else ''
        proj = (f' <a class="more-link" href="{U("project:" + a["project"], lang, cur)}">{"Ler o estudo" if lang=="pt" else "Read the case study"} →</a>') if a.get('project') else ''
        ev = tx(a['event'], lang) if lang == 'pt' or not a.get('event_en') else esc(a['event_en'])
        rows += (f'<article class="honor-row"><div class="honor-place">{tx(a["place"], lang)}</div>'
                 f'<div><p class="kicker">{tx(a["tag"], lang)}</p><h3>{ev}</h3><p>{tx(a["team"], lang)}</p>'
                 f'<p>{link}{proj}</p></div></article>')
    return caderno_head(('Caderno · Conquistas' if lang == 'pt' else 'Section · Awards'),
                        ('Quadro de honra' if lang == 'pt' else 'Honours board'),
                        ('Colocações em competições de robótica e inovação, com registros institucionais.' if lang == 'pt'
                         else 'Placings in robotics and innovation competitions, with institutional records.')) + f'''
<section class="section"><div class="wrap"><div class="honor">{rows}</div>
<p class="source">{tx(D.AWARDS_NOTE, lang)}</p></div></section>
'''


def page_sobre(lang, cur):
    P = D.PROFILE
    chron = ''.join(
        f'<li><span class="when">{tx(w, lang)}</span><div><h3>{tx(t, lang)}</h3><p>{tx(d, lang)}</p></div></li>'
        for w, t, d in D.TIMELINE)
    areas = ''.join(f'<li>{esc(p if lang=="pt" else e)}</li>' for p, e in D.AREAS)
    langs = ''.join(f'<li><b>{tx(n, lang)}</b> — {tx(d, lang)}</li>' for n, d in D.LANGUAGES)
    return caderno_head(('Perfil' if lang == 'pt' else 'Profile'),
                        ('Trajetória' if lang == 'pt' else 'Path'),
                        tx(P['summary'], lang)) + f'''
<section class="section"><div class="wrap grid-main">
  <div>{section_title('Cronologia' if lang=='pt' else 'Timeline')}<ol class="chron">{chron}</ol></div>
  <aside>
    {section_title('Áreas de atuação' if lang=='pt' else 'Areas of practice')}<ul class="dateline-list">{areas}</ul>
    {section_title('Idiomas' if lang=='pt' else 'Languages')}<ul class="dateline-list">{langs}</ul>
    <p class="source">{tx(P['lattes_note'], lang)}</p>
  </aside>
</div></section>
'''


def page_curriculo(lang, cur):
    P = D.PROFILE
    L = UI[lang]
    h = lambda t: f'<h2>{t}</h2>'
    exp = ''.join(f'<li>{tx(i, lang)}</li>' for i in D.EXPERIENCE[0]['items'])
    edu = ''.join(f'<li>{tx(e["period"], lang)} — {tx(e["title"], lang)}, {tx(e["org"], lang)}. {tx(e["note"], lang) if e.get("note") else ""}</li>' for e in D.EDUCATION)
    acad = ''.join(f'<li>{tx(a["period"], lang)} — {tx(a["title"], lang)}. {tx(a["text"], lang)}</li>' for a in D.ACADEMIC_ROLES)
    certs = ''.join(f'<li>{esc(y)} · {esc(hh)} — {tx(c, lang)} ({esc(o)})</li>' for y, hh, c, o in D.CERTIFICATIONS)
    papers = ''.join(f'<li>{tx(p["title"], lang)}. {tx(p["text"], lang)}</li>' for p in D.PAPERS)
    pres = ''.join(f'<li>{esc(y)}: {tx(t, lang)}</li>' for y, t in D.PRESENTATIONS)
    tech = ''.join(f'<li>{esc(y)}: {tx(t, lang)}</li>' for y, t in D.TECHNICAL_PROD)
    awards = ''.join(f'<li>{tx(a["place"], lang)} — {tx(a["event"], lang) if lang=="pt" or not a.get("event_en") else esc(a["event_en"])} ({tx(a["tag"], lang)})</li>' for a in D.AWARDS)
    areas = ', '.join(esc(p if lang == 'pt' else e) for p, e in D.AREAS)
    langs = ''.join(f'<li><b>{tx(n, lang)}</b>: {tx(d, lang)}</li>' for n, d in D.LANGUAGES)
    contacts = ''.join(f'<li>{esc(k)}: <a href="{u}">{esc(v)}</a></li>' for k, v, u in P['contacts'])
    return f'''
<section class="section"><div class="wrap">
<article class="doc">
  <p class="kicker">{'Currículo profissional e acadêmico' if lang=='pt' else 'Professional and academic résumé'}</p>
  <h1>Ivan Junior</h1>
  <p class="dek" style="font-style:normal">{tx(P['role'], lang)} · {tx(P['place'], lang)}</p>
  <div class="doc-actions"><button class="btn-ink" type="button" data-print>{esc(L['print'])}</button>
  <a class="more-link" href="{P['lattes']}" target="_blank" rel="noopener">{esc(L['lattes'])} ↗</a></div>
  {h('Resumo' if lang=='pt' else 'Summary')}<p>{tx(P['summary'], lang)}</p>
  {h('Experiência profissional' if lang=='pt' else 'Professional experience')}<p><b>CR Telecom</b> — {tx(D.EXPERIENCE[0]['role'], lang)}, {tx(D.EXPERIENCE[0]['period'], lang)}. {tx(D.EXPERIENCE[0]['kind'], lang)}.</p><ul>{exp}</ul>
  {h('Formação acadêmica' if lang=='pt' else 'Education')}<ul>{edu}</ul>
  {h('Atuação acadêmica, pesquisa e extensão' if lang=='pt' else 'Academic, research and outreach')}<ul>{acad}</ul>
  {h('Formação complementar' if lang=='pt' else 'Continuing education')}<ul>{certs}</ul>
  {h('Produção bibliográfica' if lang=='pt' else 'Publications')}<ul>{papers}</ul>
  {h('Apresentações de trabalho' if lang=='pt' else 'Presentations')}<ul>{pres}</ul>
  {h('Produção técnica' if lang=='pt' else 'Technical output')}<ul>{tech}</ul>
  {h('Prêmios e títulos' if lang=='pt' else 'Awards')}<ul>{awards}</ul>
  {h('Áreas de atuação' if lang=='pt' else 'Areas of practice')}<p>{areas}</p>
  {h('Idiomas' if lang=='pt' else 'Languages')}<ul>{langs}</ul>
  {h('Contatos' if lang=='pt' else 'Contacts')}<ul>{contacts}</ul>
  <p class="source">{tx(P['lattes_note'], lang)} {tx(D.CV_NOTE, lang)}</p>
</article>
</div></section>
'''


def page_galeria(lang, cur):
    items = ''
    for g in D.GALLERY:
        if g['link'].startswith('projetos/'):
            href = U('project:' + g['link'].split('/')[-1][:-5], lang, cur)
            ext = ''
        else:
            href = g['link']
            ext = ' target="_blank" rel="noopener"' if g.get('external') else ''
        thumb = (f'<div class="thumb"><img src="{esc(g["image"])}" alt="{tx(g["title"], lang)}" loading="lazy"></div>'
                 if g.get('image') else '<div class="thumb empty"></div>')
        items += (f'<a class="photo" href="{href}"{ext}>{thumb}<p class="kicker">{esc(g["kicker"])}</p>'
                  f'<h3>{tx(g["title"], lang)}</h3><p>{tx(g["text"], lang)}</p></a>')
    return caderno_head(('Galeria' if lang == 'pt' else 'Gallery'),
                        ('Registros visuais' if lang == 'pt' else 'Visual records'),
                        ('Equipes, projetos e eventos. As imagens externas mantêm seus créditos e links de origem.' if lang == 'pt'
                         else 'Teams, projects and events. External images keep their credits and source links.')) + f'''
<section class="section"><div class="wrap photos">{items}</div></section>
'''


def page_github(lang, cur):
    L = UI[lang]
    return caderno_head('GitHub', ('Código em movimento' if lang == 'pt' else 'Code in motion'),
                        ('Repositórios públicos carregados diretamente da API do GitHub.' if lang == 'pt'
                         else 'Public repositories loaded directly from the GitHub API.')) + f'''
<section class="section"><div class="wrap">
  <p id="repo-status" class="source" role="status">{'Carregando repositórios públicos…' if lang=='pt' else 'Loading public repositories…'}</p>
  <ul id="repo-list" class="repo-list"></ul>
  <p class="more-link" style="margin-top:20px;display:inline-block"><a href="{D.PROFILE['github']}" target="_blank" rel="noopener">{'Perfil completo' if lang=='pt' else 'Full profile'} ↗</a></p>
</div></section>
'''


def page_contato(lang, cur):
    ch = ''.join(
        f'<li><span class="label">{esc(k)}</span><a href="{u}"{"" if u.startswith("mailto:") else " target=\"_blank\" rel=\"noopener\""}>{esc(v)}</a></li>'
        for k, v, u in D.PROFILE['contacts'])
    return caderno_head(('Expediente' if lang == 'pt' else 'Masthead'),
                        ('Vamos conectar?' if lang == 'pt' else "Let's connect?"),
                        ('Estou aberto a trocar experiências sobre redes, infraestrutura, automação, robótica, IoT e educação tecnológica.' if lang == 'pt'
                         else 'I am open to exchanging experiences on networks, infrastructure, automation, robotics, IoT and technology education.')) + f'''
<section class="section"><div class="wrap grid-main">
  <ul class="channels">{ch}</ul>
  <aside>
    {section_title('Publicações' if lang=='pt' else 'Publications')}
    <p><a href="https://portal.ifba.edu.br/santo-amaro/noticias-2026/a-equipe-origins-lab-robot-representa-o-ifba-santo-amaro-e-conquista-1o-lugar-na-competicao-de-seguidor-de-linha-na-categoria-pro-da-erbase-2026" target="_blank" rel="noopener">{'Publicação ERBASE / IFBA' if lang=='pt' else 'ERBASE / IFBA publication'} ↗</a></p>
    {section_title('Portfólio' if lang=='pt' else 'Portfolio')}
    <p><a href="{U('projetos', lang, cur)}">{'Explorar projetos' if lang=='pt' else 'Explore projects'} →</a></p>
  </aside>
</div></section>
'''


def page_404(lang, cur):
    L = UI[lang]
    return caderno_head('Erro 404', esc(L['err']), esc(L['err_text'])) + \
        f'<section class="section"><div class="wrap"><p><a class="more-link" href="{U("home", lang, cur)}">{"Voltar à capa" if lang=="pt" else "Back to the front page"} →</a></p></div></section>'


GITHUB_JS = '''<script>
(function(){
 var list=document.getElementById('repo-list'),status=document.getElementById('repo-status');
 var en=document.documentElement.lang==='en';
 fetch('https://api.github.com/users/Ivanjuniior/repos?sort=updated&per_page=30')
  .then(function(r){if(!r.ok)throw new Error('api');return r.json();})
  .then(function(repos){
    var recent=repos.filter(function(r){return !r.fork}).slice(0,12);
    if(!recent.length)throw new Error('empty');
    status.remove();
    recent.forEach(function(r){
      var li=document.createElement('li'),a=document.createElement('a');
      a.href=r.html_url;a.target='_blank';a.rel='noopener';
      var s=document.createElement('strong');s.textContent=r.name;
      var lang=document.createElement('span');lang.textContent=r.language||'—';
      var d=document.createElement('small');d.textContent=r.description||'';
      a.append(s,lang,d);li.append(a);list.append(li);
    });
  })
  .catch(function(){status.textContent=en?'Could not load repositories right now.':'Não foi possível carregar os repositórios agora.';});
})();
</script>'''


PAGES = [
    ('home', 'index.html', 'home', 'Ivan Junior | Redes, pesquisa e robótica',
     'Boletim de redes, pesquisa e robótica de Ivan Junior: trabalho, acadêmico, projetos e laboratório.'),
    ('trabalho', 'trabalho.html', 'trabalho', 'Trabalho | Ivan Junior', 'Experiência em redes, fabricantes, conhecimentos e certificações.'),
    ('academico', 'academico.html', 'academico', 'Acadêmico | Ivan Junior', 'Pesquisa Aquamind, artigos em anais, formação e apresentações.'),
    ('projetos', 'projetos.html', 'projetos', 'Projetos | Ivan Junior', 'Estudos de caso em IoT, visão computacional, robótica e fabricação digital.'),
    ('laboratorio', 'laboratorio.html', 'laboratorio', 'Laboratório | Ivan Junior', 'Notas de bancada sobre hardware, sensores e controle.'),
    ('conquistas', 'conquistas.html', 'conquistas', 'Conquistas | Ivan Junior', 'Colocações em competições de robótica e inovação.'),
    ('sobre', 'sobre.html', 'sobre', 'Perfil | Ivan Junior', 'Trajetória, formação e atuação de Ivan Junior.'),
    ('curriculo', 'curriculo.html', 'curriculo', 'Currículo | Ivan Junior', 'Currículo profissional e acadêmico para impressão.'),
    ('galeria', 'galeria.html', 'galeria', 'Galeria | Ivan Junior', 'Registros visuais de equipes, projetos e eventos.'),
    ('github', 'github.html', 'github', 'GitHub | Ivan Junior', 'Repositórios públicos carregados da API do GitHub.'),
    ('contato', 'contato.html', 'contato', 'Contato | Ivan Junior', 'Canais de contato de Ivan Junior.'),
    ('404', '404.html', '404', 'Página não encontrada | Ivan Junior', 'Página não encontrada.'),
]
BODY = {'home': page_home, 'trabalho': page_trabalho, 'academico': page_academico, 'projetos': page_projetos,
        'laboratorio': page_laboratorio, 'conquistas': page_conquistas, 'sobre': page_sobre,
        'curriculo': page_curriculo, 'galeria': page_galeria, 'github': page_github,
        'contato': page_contato, '404': page_404}


def write(path, text):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)


def build():
    out = []
    # índice de busca (títulos e descrições)
    for key, rel, active, title, desc in PAGES:
        if key == '404':
            continue
        t = title.split(' | ')[0]
        SEARCH['pt'].append({'t': t, 'd': desc, 'u': rel})
        SEARCH['en'].append({'t': t, 'd': desc, 'u': 'en/' + rel})
    for p in D.PROJECTS:
        SEARCH['pt'].append({'t': p['title']['pt'], 'd': p['summary']['pt'], 'u': f"projetos/{p['slug']}.html"})
        SEARCH['en'].append({'t': p['title']['en'] or p['title']['pt'], 'd': p['summary']['en'] or p['summary']['pt'], 'u': f"en/projetos/{p['slug']}.html"})
    for a in D.ARTICLES:
        SEARCH['pt'].append({'t': a['title']['pt'], 'd': a['summary']['pt'], 'u': f"laboratorio/{a['slug']}.html"})
        SEARCH['en'].append({'t': a['title']['en'] or a['title']['pt'], 'd': a['summary']['en'] or a['summary']['pt'], 'u': f"en/laboratorio/{a['slug']}.html"})
    for lang in ('pt', 'en'):
        for key, rel, active, title, desc in PAGES:
            PARTIAL['flag'] = False
            cur = rel if lang == 'pt' else 'en/' + rel
            body = BODY[key](lang, cur)
            extra = GITHUB_JS if key == 'github' else ''
            out.append((cur, shell(lang, cur, active, title, desc, body, extra)))
        for p in D.PROJECTS:
            PARTIAL['flag'] = False
            cur = (f"projetos/{p['slug']}.html") if lang == 'pt' else f"en/projetos/{p['slug']}.html"
            out.append((cur, shell(lang, cur, 'projetos', p['title']['pt'] + ' | Ivan Junior', p['summary']['pt'],
                                   article_page(lang, cur, 'project', p))))
        for a in D.ARTICLES:
            PARTIAL['flag'] = False
            cur = (f"laboratorio/{a['slug']}.html") if lang == 'pt' else f"en/laboratorio/{a['slug']}.html"
            out.append((cur, shell(lang, cur, 'laboratorio', a['title']['pt'] + ' | Ivan Junior', a['summary']['pt'],
                                   article_page(lang, cur, 'article', a))))
    redirects = {'pesquisa.html': 'academico.html', 'publicacoes.html': 'academico.html',
                 'certificacoes.html': 'trabalho.html', 'trajetoria.html': 'sobre.html'}
    for old, new in redirects.items():
        out.append((old, f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                         f'<meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{SITE}/{new}"><title>Redirecionando…</title></head>'
                         f'<body><p>Esta página mudou. <a href="{new}">Continuar →</a></p></body></html>'))
    for cur, text in out:
        write(cur, text)
    return out


if __name__ == '__main__':
    print('arquivos gerados:', len(build()))
