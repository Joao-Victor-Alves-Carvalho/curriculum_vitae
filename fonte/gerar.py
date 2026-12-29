#!/usr/bin/env python3
"""Gera as páginas do portfólio (PT e EN) a partir de conteudo.py.

    python3 fonte/gerar.py

Não precisa instalar nada. Grava index.html, en/index.html, os estudos de caso e o sitemap.xml.
"""
import json
import re
from pathlib import Path
from urllib.parse import quote

import cenas as V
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
        nav = [(i["sobre"], _("Sobre", "About")), ("meridian", "Meridian"), (i["experiencia"], _("Experiência", "Experience")), (V.ANCORA["torno"](_), _("Torno CNC", "CNC lathe")),
               (_("industria", "industry"), _("Projetos", "Projects")), (i["competencias"], _("Competências", "Skills")), (i["contato"], _("Contato", "Contact"))]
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
    return '<ul class="tags">' + "".join(f"<li>{t}</li>" for t in ts) + "</ul>"


def botao(cls, href, icone, texto, extra=""):
    return f'<a class="btn {cls}" href="{href}"{extra}>{ic(icone)}{texto}</a>'


def acoes(p, com_projetos=True):
    _, R = p._, p.R
    fora = ' target="_blank" rel="noopener"'
    cv = botao("btn--primary btn--grande", R + C.PDF, "download", _("Baixar currículo (PDF)", "Download resume (PDF, in Portuguese)"), " download")
    pr = botao("btn--grande", "#" + p.ids()["destaques"], "briefcase", _("Explorar os projetos", "Explore the projects")) if com_projetos else ""
    return (f'<div class="acoes">{cv}{pr}</div><div class="contatos">'
            + botao("btn--mini btn--zap", p.zap(), "whatsapp", "WhatsApp", fora) + botao("btn--mini", C.LINKEDIN, "linkedin", "LinkedIn", fora)
            + botao("btn--mini", "mailto:" + C.EMAIL, "mail", "E-mail" if p.lang == "pt" else "Email") + "</div>")


def secao(i, titulo, corpo, cls="", intro=""):
    it = f'<p class="intro">{intro}</p>' if intro else ""
    return f"""
<section id="{i}" class="secao {cls}"><div class="wrap">
<h2>{titulo}</h2>{it}
{corpo}
</div></section>
"""


def meta(p, x):
    return f'<p class="meta">{x["meta"]} {status(p, x["status"])}</p>'


def ir(p, cid, cls="btn--light"):
    _ = p._
    return f'<p class="ir"><a class="btn {cls}" href="{p.caso(cid)}">{_("Ver o estudo de caso", "Read the case study")}<span class="so-leitor">: {p.d["casos"][cid]["curto"]}</span></a></p>'


def projeto(p, cid, visual, cls, antes=""):
    """Projeto da indústria: texto de um lado, demonstração do outro."""
    x = p.d["casos"][cid]
    return (f'<article id="{V.ANCORA[cid](p._)}" class="proj {cls}"><div class="proj__t">{meta(p, x)}<h3>{x["titulo"]}</h3>{V.ficha(p.d["cenas"][cid])}{antes}{tags(x["tags"])}{ir(p, cid)}</div>'
            f'<div class="proj__v">{visual}</div></article>')


# ---------------------------------------------------------------- página inicial
def home(lang):
    p = Pagina(lang, "index.html" if lang == "pt" else "en/index.html", "en/index.html" if lang == "pt" else "index.html")
    _, d, R, I = p._, p.d, p.R, p.ids()
    cs, ce = d["casos"], d["cenas"]
    pf = {x["id"]: x for x in d["portfolio"]}
    o = []

    # 1. Apresentação
    fatos = "".join(f"<li>{ic(i)}{t}</li>" for i, t in d["fatos"])
    o.append(f"""
<section id="{_("inicio", "home")}" class="hero">
<div class="hero__luz" aria-hidden="true"><i></i><i></i><i></i></div>{V.desenho_tecnico()}
<div class="wrap hero__g">
<div class="hero__t">
<p class="hero__cargo">{d["cargo"]} <span>{d["foco"]}</span></p>
<h1>João Victor <span>Alves Carvalho</span></h1>
<blockquote>{d["frase"]}</blockquote>
<p class="hero__lead">{d["lead"]}</p>
{acoes(p)}
<ul class="hero__fatos" aria-label="{_("Informações rápidas", "Quick facts")}">{fatos}</ul>
</div>
<div class="hero__f"><div class="retrato">{V.mostrador()}<span class="retrato__anel" aria-hidden="true"></span><img src="{R}{C.FOTO}" alt="{_("Foto de", "Photo of")} {NOME}" width="480" height="480" fetchpriority="high"></div>
{V.cadeia(d["pilares"])}</div>
</div>
</section>""")

    # 2. Sobre
    o.append(secao(I["sobre"], _("Sobre mim", "About me"),
        f'<div class="sobre"><div><p class="sobre__1">{d["sobre"][0]}</p>' + "".join(f"<p>{x}</p>" for x in d["sobre"][1:]) + f'</div><aside><h3>{_("O que procuro", "What I am looking for")}</h3><p>{d["objetivo"]}</p><ul class="lista">'
        + "".join(f"<li>{x}</li>" for x in d["objetivos"]) + f'</ul><p>{d["futuro"]}</p></aside></div>'))

    # 3. Meridian
    m = cs["meridian"]
    o.append(f"""
<section id="meridian" class="secao cena cena--meridian"><span id="{I["destaques"]}" class="ancora"></span><div class="wrap">
<header class="produto"><div>{meta(p, m)}<h2>Meridian</h2><p class="produto__s">{_("O sistema que criei para reunir em um só lugar o que o planejamento de serviços precisa saber, conferir e executar.", "The system I created to bring together in one place what service planning needs to know, check and carry out.")}</p></div>{V.ficha(ce["meridian"][:2])}</header>
{V.console(_)}
{V.ficha(ce["meridian"][2:], "ficha--linha")}
<div class="numeros"><p><b data-conta="3048">{"3.048" if lang == "pt" else "3,048"}</b>{_("testes automatizados aprovados", "automated tests passed")}</p><p><b>0</b>{_("falhas na mesma rodada", "failures in the same run")}</p><p><b>{_("Piloto", "Pilot")}</b>{_("ainda sem implantação definitiva", "not yet fully deployed")}</p></div>
{V.matriz(_)}
<figure class="video" data-media="{R}media/meridian" data-label="{_("Vídeo do Meridian em funcionamento", "Video of Meridian running")}" hidden><div></div><figcaption>{_("O Meridian em funcionamento, com dados fictícios", "Meridian running, with fictitious data")}</figcaption></figure>
<div class="pe">{tags(m["tags"])}{ir(p, "meridian", "btn--primary")}</div>
</div></section>""")

    # 4. Experiência
    nomes = {x["id"]: x["titulo"] for x in d["portfolio"]}
    nomes.update({k: v["curto"] for k, v in cs.items()})
    ex = V.trajetoria(_, cs) + '<div class="empresas">'
    for e in d["experiencia"]:
        ex += f'<article class="empresa"><header><h3>{e["empresa"]}</h3><p>{e["periodo"]}</p><p>{e["local"]}</p>{"<p class=empresa__r>" + e["resumo"] + "</p>" if e["resumo"] else ""}</header><ol class="cargos">'
        for g in e["cargos"]:
            pj = "".join(f'<a href="#{V.ANCORA[x](_)}">{nomes[x]}</a>' for x in g["projetos"])
            quando = f'<p class="cargo__q">{g["quando"]}</p>' if len(e["cargos"]) > 1 else ""
            ex += f'<li><h4>{g["cargo"]}</h4>{quando}<ul class="lista">{"".join(f"<li>{y}</li>" for y in g["itens"])}</ul>' + (f'<p class="cargo__p"><span>{_("Projetos:", "Projects:") if len(g["projetos"]) > 1 else _("Projeto:", "Project:")}</span> {pj}</p>' if pj else "") + "</li>"
        ex += "</ol></article>"
    o.append(secao(I["experiencia"], _("Experiência profissional", "Professional experience"), ex + "</div>", intro=_("Da metrologia ao planejamento de serviços, passando por quatro áreas da mesma indústria.", "From metrology to service planning, through four areas of the same industry.")))

    # 5. Mini torno CNC
    t = cs["torno"]
    li = lambda xs: '<ul class="lista">' + "".join(f"<li>{y}</li>" for y in xs) + "</ul>"
    o.append(f"""
<section id="{V.ANCORA["torno"](_)}" class="secao cena cena--torno">
<div class="abertura"><img src="{R}img/projetos/torno-prototipo.webp" alt="{_("Protótipo do mini torno CNC, com painel elétrico e proteção em acrílico", "Mini CNC lathe prototype, with electrical panel and acrylic guarding")}" width="1100" height="615" loading="lazy">
<div class="wrap">{meta(p, t)}<h2>{_("Do código à máquina", "From code to machine")}</h2><p class="produto__s">{t["titulo"]}. {_("O computador envia uma linha, a máquina executa e responde. Essa conversa é a parte que eu desenvolvi.", "The computer sends a line, the machine executes it and replies. That conversation is the part I developed.")}</p></div></div>
<div class="wrap">
{V.ficha(ce["torno"], "ficha--linha")}
<h3 class="sub">{_("Uma linha de código, um movimento", "One line of code, one movement")}</h3>
{V.simulador(_)}
<div class="lado"><div>{V.torno_comparar(_, R)}</div><div class="autoria"><h3>{_("O que eu fiz", "What I did")}</h3>{li(ce["torno_eu"])}<h3>{_("O que fizemos em equipe", "What we did as a team")}</h3>{li(ce["torno_equipe"])}{tags(t["tags"])}</div></div>
<h3 class="sub">{_("Como ele nasceu", "How it came to life")}</h3>
{V.filme(_, R)}
<div class="pe pe--custo">{EVIDENCIAS["torno"](_, R)["custo"]}{ir(p, "torno", "btn--primary")}</div>
</div></section>""")

    # 6. Indústria
    rg = '<ul class="regras">' + "".join(f"<li><b>{a}</b>{b}</li>" for a, b in ce["regras"]) + "</ul>"
    ind = projeto(p, "calendario", V.calendario(_), "proj--largo", rg) + projeto(p, "estoque", V.prateleiras(_), "proj--inv") + projeto(p, "oficina", V.oficina(_), "") + projeto(p, "irm", V.fluxo_irm(_), "proj--largo")
    ind += '<div class="trio">'
    for k, v in (("transporte", V.rotas), ("apontamentos", V.conferencia), ("dashboards", V.painel)):
        x = pf[k]
        ind += f'<article id="{V.ANCORA[k](_)}">{v(_)}{meta(p, x)}<h3>{x["titulo"]}</h3>{V.ficha(x["linhas"])}{tags(x["tags"])}</article>'
    o.append(secao(_("industria", "industry"), _("Projetos na indústria", "Industry projects"), ind + "</div>", "secao--alt", _("Planejamento, materiais, oficina e dados: problemas que encontrei no trabalho e o que fiz com eles.", "Planning, materials, workshop and data: problems I found at work and what I did about them.")))

    # 7. Acadêmicos
    ac = ""
    for k, v in (("fadiga", V.fadiga(_, R)), ("abrasometro", V.abrasometro(_, R)), ("dosador", V.dosador(_))):
        x = pf[k]
        ac += f'<article id="{V.ANCORA[k](_)}" class="acad acad--{k}"><div class="acad__v">{v}</div><div class="acad__t">{meta(p, x)}<h3>{x["titulo"]}</h3>{V.ficha(x["linhas"])}{tags(x["tags"])}</div></article>'
    o.append(secao(_("academicos", "academic"), _("Projetos acadêmicos", "Academic projects"), ac, "secao--papel", _("Três máquinas projetadas em equipe. Em todas, a modelagem 3D no Autodesk Inventor foi minha.", "Three machines designed in teams. In all of them, the 3D modeling in Autodesk Inventor was mine.")))

    # 8. Aplicativos
    telas = {"miller": [("miller-inicio", _("Tela inicial do Miller Minute, com a próxima lição", "Miller Minute home screen, with the next lesson")), ("miller-conversa", _("Conversa com um garçom em inglês no Miller Minute", "Conversation with a waiter in English in Miller Minute"))],
             "alimentar": [("alimentar-hoje", _("Tela do dia no Controle Alimentar, com calorias e nutrientes", "Daily screen of the nutrition tracker, with calories and nutrients")), ("alimentar-registro", _("Registro dos alimentos do dia no Controle Alimentar", "Daily food log in the nutrition tracker"))],
             "sirene": [("sirene-tocar", _("Prática de teclado com notas em cascata no Sirène", "Keyboard practice with falling notes in Sirène")), ("sirene-inicio", _("Tela inicial do Sirène", "Sirène home screen"))]}
    ap = ""
    for k, ts in telas.items():
        x = pf[k]
        fones = "".join(f'<span class="fone"><img src="{R}img/apps/{a}.webp" alt="{b}" width="520" height="1125" loading="lazy"></span>' for a, b in ts)
        ap += (f'<article id="{V.ANCORA[k](_)}" class="app app--{k}"><div class="app__v">{fones}</div><div class="app__t">{meta(p, x)}<h3>{x["titulo"]}</h3><p>{x["linhas"][0][1]}</p><ul class="lista">{"".join(f"<li>{y}</li>" for y in ce["apps"][k])}</ul><p class="app__e">{x["linhas"][1][1]}</p>{tags(x["tags"])}</div></article>')
    ap += V.selo(_("Capturas reais dos aplicativos, feitas em dezembro de 2026 com dados de exemplo. As telas estão em português.", "Real screenshots of the apps, taken in December 2026 with sample data. The screens are in Portuguese."), "check")
    o.append(secao(_("aplicativos", "apps"), _("Aplicativos pessoais", "Personal apps"), ap, "", _("Três ferramentas que criei para necessidades do meu dia a dia.", "Three tools I created for my own everyday needs.")))

    # Índice de todos os projetos
    fil = "".join(f'<button type="button" data-filtro="{a}" aria-pressed="{"true" if a == "todos" else "false"}">{b}</button>' for a, b in d["filtros"])
    ix = f'<div class="filtros" role="group" aria-label="{_("Filtrar projetos", "Filter projects")}">{fil}<p class="filtros__n" aria-live="polite" data-um="{_("projeto", "project")}" data-n="{_("projetos", "projects")}"></p></div><ul class="indice">'
    for x in d["portfolio"]:
        k = x["id"]
        res = d["resumo_indice"][k]
        vai = f'<a href="{p.caso(k)}">{_("Estudo de caso", "Case study")}</a>' if x.get("caso") else ""
        ix += (f'<li id="p-{k}" data-cats="{x["cats"]}">{ic(x["icone"])}<div><h3><a href="#{V.ANCORA[k](_)}">{cs[k]["curto"] if k in cs else x["titulo"]}</a></h3><p>{res}</p>'
               f'<details><summary>{_("Detalhes", "Details")}<span class="so-leitor">: {x["titulo"]}</span></summary><p>{x["meta"]}</p>{tags(x["tags"])}{vai}</details></div>{status(p, x["status"])}</li>')
    leg = "".join(f"<li>{status(p, k)} {v[1]}</li>" for k, v in d["status"].items())
    ix += f'</ul><details class="legenda"><summary>{_("O que significa cada situação", "What each status means")}</summary><ul>{leg}</ul></details>'
    o.append(secao(I["portfolio"], _("Todos os projetos em um só lugar", "All projects in one place"), ix, "secao--alt secao--indice", _("Um índice para voltar direto ao que interessa.", "An index to go straight back to what interests you.")))

    # 9. Competências
    cp = '<div class="skills">' + "".join(f'<article class="skill"><h3>{ic(i)}{t}</h3>' + "".join(f'<h4>{n}</h4><ul class="{"skill__c" if k == 0 else "tags"}">{"".join(f"<li>{x}</li>" for x in xs)}</ul>' for k, (n, xs) in enumerate(gs)) + "</article>" for i, t, gs in d["competencias"]) + "</div>"
    cp += f'<h3 class="sub">{_("Como eu trabalho", "How I work")}</h3><div class="soft">' + "".join(f'<article>{ic(i)}<h4>{t}</h4><p>{x} <a href="#{V.ANCORA[c](_)}">{cs[c]["curto"]}</a></p></article>' for i, t, x, c in d["trabalho"]) + "</div>"
    o.append(secao(I["competencias"], _("Competências e tecnologias", "Skills and technologies"), cp))

    # 10. Estudos
    ja, dev = _("Já aplico", "I already apply"), _("Estou desenvolvendo", "I am developing")
    es = f'<div class="estudos"><div class="estudos__c" aria-hidden="true"><span>{_("Área", "Area")}</span><span>{ja}</span><span>{dev}</span></div>'
    es += "".join(f'<div><h3>{ic(i)}{t}</h3><p><span class="rotulo">{ja}: </span>{a}</p><p><span class="rotulo">{dev}: </span>{b}</p></div>' for i, t, a, b in d["estudos"]) + "</div>"
    o.append(secao(I["estudos"], _("Estudos independentes", "Independent studies"), es, "secao--alt", d["estudos_intro"]))

    # 11. Formação e voluntariado
    fo = '<ol class="edu">' + "".join(f'<li>{ic(i)}<h3>{a}</h3><p>{b}</p><p>{c}</p></li>' for i, a, b, c in reversed(d["formacao"])) + "</ol>"
    fo += f'<div id="{I["voluntariado"]}" class="volunt"><h3 class="sub">{_("Voluntariado", "Volunteering")}</h3><p class="intro">{d["voluntariado_intro"]}</p><ul>' + "".join(f"<li>{ic(i)}<div><h4>{a}</h4><p>{b}</p></div></li>" for i, a, b in d["voluntariado"]) + "</ul></div>"
    o.append(secao(I["formacao"], _("Formação e voluntariado", "Education and volunteering"), fo))

    # 12. Além da engenharia
    o.append(secao(I["alem"], _("Além da engenharia", "Beyond engineering"), '<div class="alem">' + "".join(f'<article>{ILUSTRACOES[k]}<div><h3>{t}</h3><p>{x}</p></div></article>' for k, t, x in d["alem"]) + "</div>", "secao--humana", d["alem_intro"]))

    # 13. Contato
    o.append(f'<section id="{I["contato"]}" class="secao contato"><div class="hero__luz" aria-hidden="true"><i></i><i></i></div><div class="wrap"><h2>{_("Vamos conversar?", "Shall we talk?")}</h2><p>{d["contato"]}</p>{acoes(p, False)}</div></section>')

    ld = {"@context": "https://schema.org", "@type": "Person", "name": NOME, "url": url(p.caminho), "image": C.SITE + C.FOTO, "jobTitle": d["cargo"], "email": C.EMAIL,
          "worksFor": {"@type": "Organization", "name": "Sotreq S.A."}, "alumniOf": [{"@type": "CollegeOrUniversity", "name": "UNIP"}, {"@type": "EducationalOrganization", "name": "SENAI Roberto Simonsen"}],
          "address": {"@type": "PostalAddress", "addressLocality": "São Paulo", "addressCountry": "BR"}, "sameAs": [C.LINKEDIN]}
    extra = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return p.caminho, p.montar(f'{NOME} | {d["cargo"]}', d["lead"], "\n".join(o), "website", extra)


# ---------------------------------------------------------------- estudos de caso
def abertura_caso(p, cid):
    """A evidência mais forte de cada projeto abre a página: (título, html)."""
    _, R = p._, p.R
    return {
        "meridian": lambda: (_("Experimente a automação supervisionada", "Try the supervised automation"), V.console(_)),
        "torno": lambda: (_("Veja o código mover a máquina", "Watch the code move the machine"), V.simulador(_)),
        "irm": lambda: (_("Onde o tempo de parada é ganho", "Where downtime is saved"), V.fluxo_irm(_)),
        "oficina": lambda: (_("O que mudou na oficina", "What changed in the workshop"), V.oficina(_)),
        "estoque": lambda: (_("O que a análise de consumo revela", "What the consumption analysis reveals"), V.prateleiras(_)),
        "calendario": lambda: (_("O efeito do balanceamento", "The effect of balancing"), V.calendario(_)),
    }[cid]()


def cabecalho_visual(p, cid):
    _, R = p._, p.R
    if cid == "torno":
        return f'<img class="capa" src="{R}img/projetos/torno-painel.webp" alt="" width="1100" height="495" fetchpriority="high">'
    if cid == "meridian":
        return f'<div class="capa capa--pontos">{V.matriz(_, "capa")}</div>'
    return f'<div class="capa capa--{cid}" aria-hidden="true">{V.capa(cid)}</div>'


# Onde cada evidência entra no texto: depois de qual seção
DISTRIBUI = {"meridian": {"arquitetura": "objetivos", "video": "solucao"}, "torno": {"fotos": "contribuicao", "integracao": "solucao", "custo": "resultados"},
             "irm": {"tabela": "solucao"}, "oficina": {"tabela": "problema"}, "estoque": {"tabela": "solucao"}, "calendario": {"semanas": "solucao"}}
RELACIONADOS = {"meridian": ["calendario", "torno", "estoque"], "torno": ["meridian", "oficina", "irm"], "irm": ["oficina", "estoque", "calendario"],
                "oficina": ["irm", "estoque", "torno"], "estoque": ["irm", "oficina", "calendario"], "calendario": ["meridian", "irm", "estoque"]}


def caso(lang, cid):
    p = Pagina(lang, caminho_caso(lang, cid), caminho_caso("en" if lang == "pt" else "pt", cid))
    _, d, x = p._, p.d, p.d["casos"][cid]
    li = lambda xs: '<ul class="lista">' + "".join(f"<li>{y}</li>" for y in xs) + "</ul>"
    res = '<ul class="resultados">' + "".join(f'<li><span class="nat nat--{k}">{d["natureza"][k]}</span><p>{t}</p></li>' for k, t in x["resultados"]) + "</ul>" + (f'<p class="nota">{x["nota"]}</p>' if x.get("nota") else "")
    tit, ab = abertura_caso(p, cid)
    ev = EVIDENCIAS[cid](_, p.R)
    dist = {}
    for nome, onde in DISTRIBUI[cid].items():
        dist.setdefault(onde, []).append(ev[nome])
    assert sum(map(len, dist.values())) == len(ev), cid
    blocos = [("evidencias", _("evidencias", "evidence"), tit, ab),
              ("contexto", _("contexto", "context"), _("Contexto", "Context"), f'<p>{x["contexto"]}</p>'),
              ("problema", _("problema", "problem"), _("Problema identificado", "Problem identified"), li(x["problema"])),
              ("objetivos", _("objetivos", "goals"), _("Objetivos", "Goals"), li(x["objetivos"])),
              ("contribuicao", _("contribuicao", "contribution"), _("Minha contribuição", "My contribution"), li(x["contribuicao"])),
              ("solucao", _("solucao", "solution"), _("Desenvolvimento da solução", "Developing the solution"), '<ol class="etapas">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in x["etapas"]) + "</ol>"),
              ("tecnologias", _("tecnologias", "technologies"), _("Tecnologias utilizadas", "Technologies used") if cid in ("meridian", "torno") else _("Tecnologias e métodos", "Technologies and methods"), tags(x["tags"])),
              ("resultados", _("resultados", "results"), _("Resultados", "Results"), res),
              ("estado", _("estado", "status"), _("Estado atual do projeto", "Current project status"), f'<p>{status(p, x["status"])}</p><p>{x["estado"]}</p>')]
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for _k, a, t, _c in blocos)
    rel = "".join(f'<li><a href="{p.caso(k)}">{ic(d["casos"][k]["icone"])}<strong>{d["casos"][k]["curto"]}</strong><span>{d["casos"][k]["meta"]}</span></a></li>' for k in RELACIONADOS[cid])
    corpo = f"""
<section class="caso__topo caso--{cid}">{cabecalho_visual(p, cid)}<div class="wrap">
<p class="volta"><a href="{p.home}">← {_("Portfólio", "Portfolio")}</a><a href="{p.home}#{p.ids()["portfolio"]}">{_("Todos os projetos", "All projects")}</a></p>
{meta(p, x)}
<h1>{x["titulo"]}</h1><p class="caso__r">{x["resumo"]}</p>
<dl class="caso__f">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in x["fatos"])}</dl>
</div></section>
<div class="wrap caso caso--{cid}">
<nav class="caso__toc" aria-label="{_("Nesta página", "On this page")}"><p>{_("Nesta página", "On this page")}</p><ol>{toc}</ol></nav>
<div class="caso__c">{"".join(f'<section id="{a}"><h2>{t}</h2>{c}{"".join(dist.get(k, []))}</section>' for k, a, t, c in blocos)}</div>
</div>
<nav class="wrap relacionados" aria-label="{_("Projetos relacionados", "Related projects")}"><h2>{_("Projetos relacionados", "Related projects")}</h2><ul>{rel}</ul></nav>
<section class="secao contato contato--menor"><div class="wrap"><h2>{_("Quer saber mais sobre este projeto?", "Want to know more about this project?")}</h2>{acoes(p, False)}</div></section>"""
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
