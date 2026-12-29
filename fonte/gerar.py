#!/usr/bin/env python3
"""Gera as páginas do portfólio (PT e EN) a partir de conteudo.py.

    python3 fonte/gerar.py

Não precisa instalar nada. Grava index.html, en/index.html, os estudos de caso e o sitemap.xml.
"""
import json
import re
from pathlib import Path
from urllib.parse import quote

import conteudo as C
from evidencias import EVIDENCIAS, ic
from ilustracoes import ILUSTRACOES

RAIZ = Path(__file__).resolve().parent.parent
ICONES = (RAIZ / "fonte/icones.svg").read_text()
PT, EN = (lambda a, b: a), (lambda a, b: b)
NOME = "João Victor Alves Carvalho"
DADOS = {"pt": C.dados(PT), "en": C.dados(EN)}
FONTES = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap"
FAVICON = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%231d3557'/><text x='50%25' y='54%25' text-anchor='middle' dominant-baseline='middle' font-family='Arial' font-weight='700' font-size='28' fill='%23ffffff'>JV</text></svg>"


def caminho_caso(lang, cid):
    return ("projetos/" if lang == "pt" else "en/projects/") + DADOS[lang]["casos"][cid]["slug"] + ".html"


def url(caminho):
    return C.SITE + re.sub(r"index\.html$", "", caminho)


class Pagina:
    """Contexto de uma página: idioma, caminho e a página equivalente no outro idioma."""

    def __init__(s, lang, caminho, outro):
        s.lang, s.caminho, s.outro = lang, caminho, outro
        s._ = PT if lang == "pt" else EN
        s.d = DADOS[lang]
        s.R = "../" * caminho.count("/")
        s.home = s.R + ("" if lang == "pt" else "en/") + "index.html"

    def caso(s, cid):
        return s.R + caminho_caso(s.lang, cid)

    def zap(s):
        t = s._("Olá, João Victor! Vi seu portfólio e gostaria de conversar.", "Hi João Victor! I saw your portfolio and would like to talk.")
        return f"https://wa.me/{C.FONE}?text={quote(t)}"

    def ids(s):
        return dict(sobre=s._("sobre", "about"), destaques=s._("projetos", "projects"), experiencia=s._("experiencia", "experience"), portfolio="portfolio",
                    competencias=s._("competencias", "skills"), estudos=s._("estudos", "studies"), formacao=s._("formacao", "education"),
                    voluntariado=s._("voluntariado", "volunteering"), alem=s._("alem", "beyond"), contato=s._("contato", "contact"))

    def montar(s, titulo, descricao, corpo, tipo="website", extra=""):
        _, R, i = s._, s.R, s.ids()
        pt, en = (s.caminho, s.outro) if s.lang == "pt" else (s.outro, s.caminho)
        ancora = "" if s.caminho.endswith("index.html") else s.home
        nav = [(i["sobre"], _("Sobre", "About")), (i["destaques"], _("Projetos", "Projects")), (i["experiencia"], _("Experiência", "Experience")),
               (i["competencias"], _("Competências", "Skills")), (i["formacao"], _("Formação", "Education")), (i["contato"], _("Contato", "Contact"))]
        itens = "".join(f'<li><a href="{ancora}#{a}">{t}</a></li>' for a, t in nav)
        usados = set(re.findall(r'href="#(i-[\w-]+)"', corpo))
        simb = "\n".join(m for m in re.findall(r"<symbol.*?</symbol>", ICONES, re.S) if re.search(r'id="([^"]+)"', m).group(1) in usados)
        return f'''<!DOCTYPE html>
<html lang="{_("pt-BR", "en")}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#0b1324">
  <title>{titulo}</title>
  <meta name="description" content="{descricao}">
  <meta name="author" content="{NOME}">
  <link rel="canonical" href="{url(s.caminho)}">
  <link rel="alternate" hreflang="pt-BR" href="{url(pt)}">
  <link rel="alternate" hreflang="en" href="{url(en)}">
  <link rel="alternate" hreflang="x-default" href="{url(pt)}">
  <meta property="og:type" content="{tipo}">
  <meta property="og:site_name" content="{NOME}">
  <meta property="og:locale" content="{_("pt_BR", "en_US")}">
  <meta property="og:url" content="{url(s.caminho)}">
  <meta property="og:title" content="{titulo}">
  <meta property="og:description" content="{descricao}">
  <meta property="og:image" content="{C.SITE}img/{_("compartilhar", "share")}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{NOME}, {s.d["cargo"]}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{FAVICON}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTES}" rel="stylesheet">
  <link rel="stylesheet" href="{R}style.css">
  <script>document.documentElement.classList.add("js")</script>
  <script src="{R}script.js" defer></script>{extra}
</head>
<body data-close="{_("Fechar", "Close")}" data-beta="{_("Versão beta", "Beta version")}">
  <svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true"><defs>
{simb}
  </defs></svg>
  <a class="skip" href="#{_("conteudo", "content")}">{_("Pular para o conteúdo", "Skip to content")}</a>
  <div class="progress" aria-hidden="true"></div>
  <header class="topbar">
    <div class="wrap topbar__inner">
      <a class="brand" href="{s.home}">João Victor <span>Alves Carvalho</span></a>
      <button class="menu-toggle" type="button" aria-label="{_("Menu", "Menu")}" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
      <nav id="menu" aria-label="{_("Navegação principal", "Main navigation")}"><ul>{itens}</ul></nav>
      <a class="lang" href="{R}{s.outro}" hreflang="{_("en", "pt-BR")}" lang="{_("en", "pt-BR")}" aria-label="{_("View this page in English", "Ver esta página em português")}">{_("EN", "PT")}</a>
    </div>
  </header>
  <main id="{_("conteudo", "content")}">
{corpo}
  </main>
  <footer class="footer"><div class="wrap"><p>© 2026 {NOME}</p></div></footer>
</body>
</html>
'''


def status(p, chave):
    return f'<span class="status status--{chave}">{p.d["status"][chave][0]}</span>'


def tags(ts):
    return '<ul class="tags tags--small">' + "".join(f"<li>{t}</li>" for t in ts) + "</ul>"


def botao(cls, href, icone, texto, extra=""):
    return f'<a class="btn {cls}" href="{href}"{extra}>{ic(icone)}{texto}</a>'


def acoes(p, com_projetos=True):
    _, R = p._, p.R
    fora = ' target="_blank" rel="noopener"'
    cv = botao("btn--primary btn--grande", R + C.PDF, "download", _("Baixar currículo (PDF)", "Download résumé (PDF, in Portuguese)"), " download")
    pr = botao("btn--grande", "#" + p.ids()["destaques"], "briefcase", _("Conheça meus projetos", "See my projects")) if com_projetos else ""
    return (f'<div class="hero__actions">{cv}{pr}</div><div class="contatos">'
            + botao("btn--mini", p.zap(), "whatsapp", "WhatsApp", fora) + botao("btn--mini", C.LINKEDIN, "linkedin", "LinkedIn", fora)
            + botao("btn--mini", "mailto:" + C.EMAIL, "mail", "E-mail" if p.lang == "pt" else "Email") + "</div>")


def secao(i, titulo, corpo, alt=False, intro=""):
    it = f'<p class="section__intro">{intro}</p>' if intro else ""
    return f'''
<section id="{i}" class="section{" section--alt" if alt else ""}"><div class="wrap">
<h2>{titulo}</h2>{it}
{corpo}
</div></section>
'''


def home(lang):
    p = Pagina(lang, "index.html" if lang == "pt" else "en/index.html", "en/index.html" if lang == "pt" else "index.html")
    _, d, R, I = p._, p.d, p.R, p.ids()
    cs = d["casos"]
    ler = _("Ver estudo de caso", "Read the case study")
    o = []

    fatos = "".join(f"<li>{ic(i)}{t}</li>" for i, t in d["fatos"])
    o.append(f'''
<section id="{_("inicio", "home")}" class="hero">
<div class="hero__bg" aria-hidden="true"><div class="hero__grid"></div></div>
<div class="wrap hero__inner">
<div class="hero__text">
<p class="hero__role">{d["cargo"]} <span>{d["foco"]}</span></p>
<h1>{NOME}</h1>
<blockquote class="hero__quote">{d["frase"]}</blockquote>
<p class="hero__lead">{d["lead"]}</p>
{acoes(p)}
<ul class="hero__facts" aria-label="{_("Informações rápidas", "Quick facts")}">{fatos}</ul>
</div>
<div class="hero__photo"><img src="{R}{C.FOTO}" alt="{_("Foto de", "Photo of")} {NOME}" width="480" height="480" fetchpriority="high"></div>
</div>
</section>
<section class="pillars" aria-label="{_("Áreas de atuação", "Areas of expertise")}"><div class="wrap pillars__grid">''')
    o.append("".join(f'<div><span class="ico-badge">{ic(i)}</span><h2>{a}</h2><p>{b}</p></div>' for i, a, b in d["pilares"]) + "</div></section>")

    o.append(secao(I["sobre"], _("Sobre mim", "About me"),
        '<div class="grid-2"><div>' + "".join(f"<p>{x}</p>" for x in d["sobre"]) + f'</div><div class="goals"><h3>{_("O que procuro", "What I am looking for")}</h3><p>{d["objetivo"]}</p><ul class="lista">'
        + "".join(f"<li>{x}</li>" for x in d["objetivos"]) + f'</ul><p>{d["futuro"]}</p></div></div>'))

    m, t = cs["meridian"], cs["torno"]
    stats = [("3.048" if lang == "pt" else "3,048", _("testes automatizados aprovados em 22/10/2026", "automated tests passed on October 22, 2026")), ("0", _("falhas nessa rodada de testes", "failures in that test run")),
             (_("Piloto", "Pilot"), _("em testes supervisionados, sem implantação definitiva", "in supervised tests, not fully deployed"))]
    dest = f'''<article class="destaque">
<div><p class="project__meta">{m["meta"]} {status(p, m["status"])}</p><h3><a href="{p.caso("meridian")}">{m["titulo"]}</a></h3><p>{m["resumo"]}</p>
<dl class="pr"><dt>{_("Problema", "Problem")}</dt><dd>{_("Informações espalhadas e muitas etapas manuais no planejamento.", "Scattered information and many manual planning steps.")}</dd><dt>{_("Solução", "Solution")}</dt><dd>{_("Um só lugar para consultar, conferir e executar, integrado a SAP e Excel.", "One place to consult, check and execute, integrated with SAP and Excel.")}</dd></dl>
{tags(m["tags"])}<p class="ir"><a class="btn btn--primary" href="{p.caso("meridian")}">{ler}</a></p></div>
<dl class="featured__stats">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in stats)}</dl></article>
<article class="destaque destaque--claro"><img src="{R}img/projetos/torno-prototipo.webp" alt="{_("Protótipo do mini torno CNC, com painel elétrico e proteção em acrílico", "Mini CNC lathe prototype, with electrical panel and acrylic guarding")}" width="1100" height="615" loading="lazy">
<div><p class="project__meta">{t["meta"]} {status(p, t["status"])}</p><h3><a href="{p.caso("torno")}">{t["titulo"]}</a></h3><p>{t["resumo"]}</p>
<p>{_("Fiz manualmente a integração entre o Python e o Arduino e toda a modelagem 3D no Inventor.", "I hand-built the Python and Arduino integration and did all the 3D modeling in Inventor.")}</p>
{tags(t["tags"][:6])}<p class="ir"><a class="btn btn--light" href="{p.caso("torno")}">{ler}</a></p></div></article>
<h3 class="subhead">{_("Projetos na indústria", "Industry projects")}</h3><div class="industria">'''
    dest += "".join(f'<article class="project"><p class="project__meta">{cs[i]["meta"]}</p><h4><a href="{p.caso(i)}">{cs[i]["titulo"]}</a></h4><p>{cs[i]["resumo"]}</p><p class="project__pe">{status(p, cs[i]["status"])}<span class="mais" aria-hidden="true">{ler}</span></p></article>' for i in ("estoque", "oficina", "irm", "calendario")) + "</div>"
    o.append(secao(I["destaques"], _("Projetos em destaque", "Featured projects"), dest, True,
                   _("Problemas reais da indústria e o que construí para resolvê-los.", "Real industry problems and what I built to solve them.")))

    nomes = {x["id"]: x["titulo"] for x in d["portfolio"]}
    nomes.update({k: v["curto"] for k, v in cs.items()})
    ex = '<div class="empresas">'
    for e in d["experiencia"]:
        ex += f'<article class="empresa"><header><h3>{e["empresa"]}</h3><p>{e["periodo"]}</p><p>{e["local"]}</p>{"<p class=empresa__r>" + e["resumo"] + "</p>" if e["resumo"] else ""}</header><ol class="cargos">'
        for g in e["cargos"]:
            pj = "".join(f'<a href="{p.caso(x) if x in cs else "#p-" + x}">{nomes[x]}</a>' for x in g["projetos"])
            quando = f'<p class="cargo__q">{g["quando"]}</p>' if len(e["cargos"]) > 1 else ""
            ex += f'<li><h4>{g["cargo"]}</h4>{quando}<ul class="lista">{"".join(f"<li>{y}</li>" for y in g["itens"])}</ul>' + (f'<p class="cargo__p"><span>{_("Projetos:", "Projects:") if len(g["projetos"]) > 1 else _("Projeto:", "Project:")}</span> {pj}</p>' if pj else "") + "</li>"
        ex += "</ol></article>"
    o.append(secao(I["experiencia"], _("Experiência profissional", "Professional experience"), ex + "</div>"))

    fil = "".join(f'<button type="button" data-filtro="{a}" aria-pressed="{"true" if a == "todos" else "false"}">{b}</button>' for a, b in d["filtros"])
    pf = f'<div class="filtros" role="group" aria-label="{_("Filtrar projetos", "Filter projects")}">{fil}<p class="filtros__n" aria-live="polite" data-um="{_("projeto", "project")}" data-n="{_("projetos", "projects")}"></p></div><div class="portfolio">'
    for x in d["portfolio"]:
        im = ""
        if x.get("img"):
            a, w, h, alt = x["img"]
            im = f'<button type="button" class="foto__btn" data-zoom="{R}img/projetos/{a}" aria-label="{_("Ampliar imagem", "Enlarge image")}: {alt}"><img src="{R}img/projetos/{a}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></button>'
        ln = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in x["linhas"])
        vai = f'<p class="ir"><a href="{p.caso(x["caso"])}">{ler}</a></p>' if x.get("caso") else ""
        pf += f'''
<details id="p-{x["id"]}" data-cats="{x["cats"]}"><summary>{ic(x["icone"])}<span class="pt"><strong>{x["titulo"]}</strong><small>{x["meta"]}</small></span>{status(p, x["status"])}</summary>
<div class="corpo{" corpo--img" if im else ""}"><div><dl class="pr">{ln}</dl>{tags(x["tags"])}{vai}</div>{im}</div></details>'''
    leg = "".join(f"<li>{status(p, k)} {v[1]}</li>" for k, v in d["status"].items())
    pf += f'</div><details class="legenda"><summary>{_("O que significa cada situação", "What each status means")}</summary><ul>{leg}</ul></details>'
    o.append(secao(I["portfolio"], _("Portfólio completo", "Full portfolio"), pf, True, _("Todos os projetos, na indústria, nos estudos e em casa. Abra um item para ver os detalhes.", "All projects, from industry, studies and home. Open an item to see the details.")))

    cp = '<div class="skills">' + "".join(f'<article class="skill"><h3>{ic(i)}{t}</h3>' + "".join(f'<h4>{n}</h4><ul class="tags">{"".join(f"<li>{x}</li>" for x in xs)}</ul>' for n, xs in gs) + "</article>" for i, t, gs in d["competencias"]) + "</div>"
    cp += f'<h3 class="subhead">{_("Como eu trabalho", "How I work")}</h3><div class="soft">' + "".join(f'<article>{ic(i)}<h4>{t}</h4><p>{x}</p><a href="{p.caso(c)}">{cs[c]["curto"]}</a></article>' for i, t, x, c in d["trabalho"]) + "</div>"
    o.append(secao(I["competencias"], _("Competências e tecnologias", "Skills and technologies"), cp))

    ja, dev = _("Já aplico", "I already apply"), _("Estou desenvolvendo", "I am developing")
    es = f'<div class="estudos"><div class="estudos__c" aria-hidden="true"><span>{_("Área", "Area")}</span><span>{ja}</span><span>{dev}</span></div>'
    es += "".join(f'<div><h3>{ic(i)}{t}</h3><p><span class="rotulo">{ja}: </span>{a}</p><p><span class="rotulo">{dev}: </span>{b}</p></div>' for i, t, a, b in d["estudos"]) + "</div>"
    o.append(secao(I["estudos"], _("Estudos independentes", "Independent studies"), es, True, d["estudos_intro"]))

    o.append(secao(I["formacao"], _("Formação e certificações", "Education and certifications"), '<div class="edu">' + "".join(f'<article>{ic(i)}<h3>{a}</h3><p>{b}</p><p>{c}</p></article>' for i, a, b, c in d["formacao"]) + "</div>"))
    o.append(secao(I["voluntariado"], _("Voluntariado", "Volunteering"), '<div class="edu">' + "".join(f'<article>{ic(i)}<h3>{a}</h3><p>{b}</p></article>' for i, a, b in d["voluntariado"]) + "</div>", True, d["voluntariado_intro"]))
    o.append(secao(I["alem"], _("Além da engenharia", "Beyond engineering"), '<div class="alem">' + "".join(f'<article>{ILUSTRACOES[k]}<h3>{t}</h3><p>{x}</p></article>' for k, t, x in d["alem"]) + "</div>", False, d["alem_intro"]))
    o.append(f'<section id="{I["contato"]}" class="section contact"><div class="wrap contact__inner"><h2>{_("Vamos conversar?", "Shall we talk?")}</h2><p>{d["contato"]}</p>{acoes(p, False)}</div></section>')

    ld = {"@context": "https://schema.org", "@type": "Person", "name": NOME, "url": url(p.caminho), "image": C.SITE + C.FOTO, "jobTitle": d["cargo"], "email": C.EMAIL,
          "worksFor": {"@type": "Organization", "name": "Sotreq S.A."}, "alumniOf": [{"@type": "CollegeOrUniversity", "name": "UNIP"}, {"@type": "EducationalOrganization", "name": "SENAI Roberto Simonsen"}],
          "address": {"@type": "PostalAddress", "addressLocality": "São Paulo", "addressCountry": "BR"}, "sameAs": [C.LINKEDIN]}
    extra = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return p.caminho, p.montar(f'{NOME} | {d["cargo"]}', d["lead"], "\n".join(o), "website", extra)


def caso(lang, cid):
    p = Pagina(lang, caminho_caso(lang, cid), caminho_caso("en" if lang == "pt" else "pt", cid))
    _, d, x = p._, p.d, p.d["casos"][cid]
    li = lambda xs: '<ul class="lista">' + "".join(f"<li>{y}</li>" for y in xs) + "</ul>"
    res = '<ul class="resultados">' + "".join(f'<li><span class="nat nat--{k}">{d["natureza"][k]}</span><p>{t}</p></li>' for k, t in x["resultados"]) + "</ul>" + (f'<p class="nota">{x["nota"]}</p>' if x.get("nota") else "")
    st = d["status"][x["status"]]
    blocos = [(_("contexto", "context"), _("Contexto", "Context"), f'<p>{x["contexto"]}</p>'),
              (_("problema", "problem"), _("Problema identificado", "Problem identified"), li(x["problema"])),
              (_("objetivos", "goals"), _("Objetivos", "Goals"), li(x["objetivos"])),
              (_("contribuicao", "contribution"), _("Minha contribuição", "My contribution"), li(x["contribuicao"])),
              (_("solucao", "solution"), _("Desenvolvimento da solução", "Developing the solution"), '<ol class="etapas">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in x["etapas"]) + "</ol>"),
              (_("tecnologias", "technologies"), _("Tecnologias utilizadas", "Technologies used") if cid in ("meridian", "torno") else _("Tecnologias e métodos", "Technologies and methods"), tags(x["tags"])),
              (_("evidencias", "evidence"), _("Evidências visuais", "Visual evidence"), EVIDENCIAS[cid](_, p.R)),
              (_("resultados", "results"), _("Resultados", "Results"), res),
              (_("estado", "status"), _("Estado atual do projeto", "Current project status"), f'<p>{status(p, x["status"])}</p><p>{x["estado"]}</p>')]
    o = d["ordem_casos"]
    k = o.index(cid)
    ant, prox = o[k - 1], o[(k + 1) % len(o)]
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t, _c in blocos)
    corpo = f'''
<section class="caso__topo"><div class="wrap">
<p class="volta"><a href="{p.home}#{p.ids()["destaques"]}">← {_("Todos os projetos", "All projects")}</a></p>
<p class="project__meta">{x["meta"]} {status(p, x["status"])}</p>
<h1>{x["titulo"]}</h1><p class="caso__r">{x["resumo"]}</p>
<dl class="caso__f">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in x["fatos"])}</dl>
</div></section>
<div class="wrap caso">
<nav class="caso__toc" aria-label="{_("Nesta página", "On this page")}"><p>{_("Nesta página", "On this page")}</p><ol>{toc}</ol></nav>
<div class="caso__c">{"".join(f'<section id="{a}"><h2>{t}</h2>{c}</section>' for a, t, c in blocos)}</div>
</div>
<nav class="wrap vizinhos" aria-label="{_("Outros estudos de caso", "Other case studies")}"><a href="{p.caso(ant)}"><small>← {_("Anterior", "Previous")}</small>{d["casos"][ant]["curto"]}</a><a href="{p.caso(prox)}"><small>{_("Próximo", "Next")} →</small>{d["casos"][prox]["curto"]}</a></nav>
<section class="section contact contact--menor"><div class="wrap contact__inner"><h2>{_("Quer saber mais sobre este projeto?", "Want to know more about this project?")}</h2>{acoes(p, False)}</div></section>'''
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": NOME, "item": url("index.html" if lang == "pt" else "en/index.html")}, {"@type": "ListItem", "position": 2, "name": x["curto"], "item": url(p.caminho)}]}
    return p.caminho, p.montar(f'{x["curto"]} | {NOME}', x["resumo"], corpo, "article", f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


def main():
    pag = []
    for lang in ("pt", "en"):
        pag.append(home(lang))
        pag += [caso(lang, c) for c in DADOS[lang]["ordem_casos"]]
    for cam, html in pag:
        f = RAIZ / cam
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(re.sub(r" · (\d{4})\b", r" ·&nbsp;\1", html), encoding="utf-8")
        print(f"{cam}  {len(html.encode()) // 1024} KB")
    (RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{url(c)}</loc></url>\n" for c, _h in pag) + "</urlset>\n")


if __name__ == "__main__":
    main()
