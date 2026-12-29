"""Cenas visuais da V3: demonstrações interativas e ilustrações em SVG.

Regra da casa: tudo que imita um sistema da empresa usa dados fictícios e diz isso na tela.
Toda cena continua legível sem JavaScript; o script só acrescenta movimento e interação.
"""
import math
import random

from evidencias import ficticio, ic

LARANJA, AMBAR, AZUL = "#f97316", "#fbbf24", "#5aa0e6"


def selo(texto, icone="sparkles"):
    return f'<p class="ficticio">{ic(icone)}{texto}</p>'


def ficha(linhas, cls=""):
    """Problema, contribuição, resultado... sempre visíveis."""
    return f'<dl class="ficha {cls}">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in linhas) + "</dl>"


# ---------------------------------------------------------------- apresentação
def mostrador():
    """Anel graduado ao redor da foto, como o mostrador de um relógio comparador."""
    t = ""
    for i in range(120):
        g = i * 3
        r1 = 236 if i % 10 == 0 else 229 if i % 5 == 0 else 224
        a = math.radians(g - 90)
        t += f'<path class="{"g" if i % 10 == 0 else "p"}" d="M{250 + 218 * math.cos(a):.1f} {250 + 218 * math.sin(a):.1f}L{250 + r1 * math.cos(a):.1f} {250 + r1 * math.sin(a):.1f}"/>'
    return f'<svg class="mostrador" viewBox="0 0 500 500" aria-hidden="true">{t}<g class="ponteiro"><path d="M250 6l7 15h-14z"/></g></svg>'


def engrenagem(dentes, raio, alt=16):
    p = []
    for i in range(dentes):
        for f, r in ((0, raio), (.22, raio + alt), (.5, raio + alt), (.72, raio)):
            a = 2 * math.pi * (i + f) / dentes
            p.append(f"{r * math.cos(a):.1f} {r * math.sin(a):.1f}")
    return "M" + "L".join(p) + "Z"


def desenho_tecnico():
    """Traços de prancheta no fundo da primeira tela."""
    return (f'<svg class="hero__traco" viewBox="0 0 1440 860" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<g transform="translate(1085 400)"><g class="gira"><path d="{engrenagem(44, 352)}"/><circle r="322"/></g></g>'
            f'<g transform="translate(1392 742)"><g class="gira gira--inv"><path d="{engrenagem(18, 138)}"/><circle r="104"/><circle r="38"/></g></g>'
            '<g class="peca"><path pathLength="1" d="M60 700H190V672H380V640H560V790H380V758H190V730H60Z"/><path class="eixo" d="M20 715H610"/>'
            '<path class="cota" d="M60 742V824M190 742V824M380 770V824M560 802V824M60 814H560"/></g></svg>')


def cadeia(pilares):
    """Os três pilares como uma cota em série de desenho técnico."""
    return '<ul class="cadeia">' + "".join(f"<li><strong>{t}</strong><span>{x}</span></li>" for _i, t, x in pilares) + "</ul>"


# -------------------------------------------------------------------- Meridian
def matriz(_, uid="pontos"):
    """127 x 24 = 3.048 pontos: um para cada teste aprovado."""
    assert 127 * 24 == 3048
    return (f'<figure class="matriz"><svg viewBox="0 0 1270 240" role="img" aria-label="{_("3.048 pontos, um para cada teste aprovado", "3,048 dots, one for each passed test")}">'
            f'<defs><pattern id="{uid}" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="3.1" fill="#fff"/></pattern>'
            f'<linearGradient id="{uid}-c"><stop stop-color="{AZUL}"/><stop offset=".55" stop-color="{AMBAR}"/><stop offset="1" stop-color="{LARANJA}"/></linearGradient>'
            f'<mask id="{uid}-m"><rect width="1270" height="240" fill="url(#{uid})"/></mask></defs>'
            f'<rect width="1270" height="240" fill="url(#{uid}-c)" mask="url(#{uid}-m)"/></svg>'
            f'<figcaption>{_("Cada ponto é um dos 3.048 testes automatizados aprovados em 22/10/2026. Nenhum falhou.", "Each dot is one of the 3,048 automated tests passed on October 22, 2026. None failed.")}</figcaption></figure>')


def console(_):
    """Automação supervisionada: validar, corrigir o que falta e autorizar."""
    serv = [_("Revisão anual", "Annual overhaul"), _("Inspeção", "Inspection"), _("Preventiva", "Preventive")]
    linhas = [("EQ-001", _("Cliente A", "Customer A"), serv[0], 1), ("EQ-002", _("Cliente A", "Customer A"), serv[1], 1),
              ("EQ-003", _("Cliente B", "Customer B"), "—", 0), ("EQ-004", _("Cliente C", "Customer C"), serv[2], 1)]
    trs = "".join(f'<tr data-ok="{ok}"><th scope="row">{a}</th><td>{b}</td><td data-serv>{c}</td><td class="st">{_("Aguardando", "Waiting")}</td></tr>' for a, b, c, ok in linhas)
    no = lambda i, k, t, x: f'<li data-no="{k}">{ic(i)}<strong>{t}</strong><span>{x}</span></li>'
    txt = dict(ini=_("Quatro solicitações chegaram da planilha. Comece pela conferência.", "Four requests arrived from the spreadsheet. Start with the check."),
               falta=_("3 prontas e 1 com dado faltando. Complete o serviço do EQ-003 ou autorize só as que estão certas.", "3 ready and 1 with missing data. Fill in the EQ-003 service or approve only the correct ones."),
               todas=_("Agora as 4 estão certas. O sistema continua parado até você autorizar.", "All 4 are now correct. The system stays idle until you approve."),
               roda=_("Executando no SAP, uma por vez, com você acompanhando.", "Running in SAP, one at a time, while you watch."),
               fim4=_("Pronto: 4 executadas. Nada aconteceu sem a sua autorização.", "Done: 4 executed. Nothing happened without your approval."),
               fim3=_("Pronto: 3 executadas e 1 separada para correção. Nada aconteceu sem a sua autorização.", "Done: 3 executed and 1 set aside for correction. Nothing happened without your approval."),
               b0=_("Conferir os dados", "Check the data"), b1=_("Autorizar a execução", "Approve execution"), b2=_("Executando…", "Running…"), b3=_("Recomeçar", "Start over"),
               s0=_("Aguardando", "Waiting"), s1=_("Conferido", "Checked"), s2=_("Falta o serviço", "Service missing"), s3=_("Executando", "Running"), s4=_("Concluído", "Done"), s5=_("Fora do lote", "Left out"),
               corrige=_("Completar", "Fill in"), corrigido=serv[2])
    dd = "".join(f' data-{k}="{v}"' for k, v in txt.items())
    return (f'<div class="console" data-console{dd}>'
            '<ol class="nos">' + no("clipboard", "excel", "Excel", _("As planilhas do dia a dia entram como estão", "Everyday spreadsheets come in as they are"))
            + no("monitor", "meridian", "Meridian", _("Organiza, confere e espera a decisão de uma pessoa", "Organizes, checks and waits for a person’s decision"))
            + no("zap", "sap", "SAP", _("Recebe as etapas autorizadas, com acompanhamento", "Receives the approved steps, under supervision")) + "</ol>"
            f'<div class="console__j"><div class="window-bar" aria-hidden="true"><span></span><span></span><span></span><p>{_("simulação do conceito", "concept simulation")}</p></div>'
            f'<table><caption class="so-leitor">{_("Solicitações da simulação", "Simulation requests")}</caption><thead><tr><th scope="col">{_("Equipamento", "Equipment")}</th><th scope="col">{_("Cliente", "Customer")}</th><th scope="col">{_("Serviço", "Service")}</th><th scope="col">{_("Situação", "Status")}</th></tr></thead><tbody>{trs}</tbody></table>'
            f'<div class="console__pe"><p aria-live="polite">{txt["ini"]}</p><button type="button" class="btn btn--primary">{txt["b0"]}</button></div></div>'
            + selo(_("Simulação com dados fictícios. Esta não é a tela real do Meridian.", "Simulation with fictitious data. This is not Meridian’s actual screen.")) + "</div>")


# ------------------------------------------------------------------ mini torno
PROGRAMA = ["T0101", "G00 X40 Z5", "G00 X25 Z2", "G01 Z-30", "G00 X32", "G00 Z2", "G00 X20", "G01 Z-30", "G00 X32", "G00 Z2", "G00 X15", "G01 Z-10", "G00 X40 Z5"]


def perfil(raios, x0=245, passo=3.5, cy=150):
    """Contorno da peça a partir do raio (px) de cada fatia de 0,5 mm, da ponta livre até a placa."""
    cima = "".join(f"L{x0 + i * passo:.1f} {cy - r:.1f}L{x0 + (i + 1) * passo:.1f} {cy - r:.1f}" for i, r in enumerate(raios))
    baixo = "".join(f"L{x0 + (i + 1) * passo:.1f} {cy + r:.1f}L{x0 + i * passo:.1f} {cy + r:.1f}" for i, r in reversed(list(enumerate(raios))))
    return "M" + (cima + baixo)[1:] + "Z"


def simulador(_):
    pronto = perfil([37.5] * 20 + [50] * 40 + [75] * 30)
    cod = "".join(f"<li>{l}</li>" for l in PROGRAMA)
    no = lambda i, k, t, x: f'<li data-no="{k}">{ic(i)}<strong>{t}</strong><span>{x}</span></li>'
    serial = "\n".join(f"→ {l}\n← {_('Ferramenta 1 definida', 'Tool 1 set') if l[0] == 'T' else 'Ok'}" for l in PROGRAMA[-2:])
    return f'''<div class="sim-torno" data-torno data-ferramenta="{_("Ferramenta 1 definida", "Tool 1 set")}" data-roda="{_("Executar o programa", "Run the program")}" data-pausa="{_("Pausar", "Pause")}" data-segue="{_("Continuar", "Resume")}">
<ol class="nos nos--4">{no("monitor", "py", _("Interface em Python", "Python interface"), _("lê o código G e envia uma linha", "reads the G-code and sends one line"))}{no("cable", "serial", _("Comunicação serial", "Serial link"), _("leva o comando e traz o “Ok”", "carries the command, returns the “Ok”"))}{no("cpu", "ino", _("Arduino em C++", "Arduino in C++"), _("interpreta e gera os pulsos", "interprets and generates the pulses"))}{no("cog", "motor", _("Motores de passo", "Stepper motors"), _("movem os eixos X e Z", "move the X and Z axes"))}</ol>
<div class="sim-torno__g">
<div class="sim-torno__m"><svg viewBox="0 0 720 384" role="img" aria-label="{_("Vista superior simplificada do torno: a ferramenta avança e forma uma peça com três diâmetros", "Simplified top view of the lathe: the tool advances and shapes a part with three diameters")}">
<defs><linearGradient id="aco" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#5d6b80"/><stop offset=".3" stop-color="#e9eef5"/><stop offset=".5" stop-color="#b9c5d5"/><stop offset="1" stop-color="#465266"/></linearGradient>
<linearGradient id="carc" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#1d2738"/><stop offset=".35" stop-color="#4a5870"/><stop offset="1" stop-color="#151d2b"/></linearGradient>
<clipPath id="placa"><rect x="560" y="58" width="52" height="184" rx="6"/></clipPath></defs>
<path class="tr-grade" d="M40 40H700M40 95H700M40 150H700M40 205H700M40 260H700M105 20V300M175 20V300M245 20V300M315 20V300M385 20V300M455 20V300M525 20V300"/>
<rect x="612" y="78" width="100" height="144" rx="12" fill="url(#carc)"/><path d="M634 86v128M656 86v128M678 86v128" stroke="#0b1324" stroke-width="4" opacity=".6"/>
<g clip-path="url(#placa)"><rect x="560" y="58" width="52" height="184" fill="url(#aco)"/><g class="tr-giro"><path d="M560 30h52M560 76h52M560 122h52M560 168h52M560 214h52M560 260h52M560 306h52" stroke="#1d2738" stroke-width="7" opacity=".55"/></g></g>
<path class="tr-bruto" d="M245 75H560M245 225H560M245 75V225"/>
<path class="tr-peca" data-peca fill="url(#aco)" d="{pronto}"/><path class="tr-eixo" d="M200 150H712"/>
<rect x="60" y="338" width="600" height="12" rx="4" fill="#2a3850"/><rect x="60" y="362" width="600" height="8" rx="4" fill="#2a3850"/>
<g data-carro transform="translate(210 250)"><rect x="-26" y="42" width="52" height="100" rx="5" fill="#6b7a91"/><rect x="-9" y="10" width="18" height="40" rx="2" fill="#39475d"/><path d="M-9 14L0 0L9 14z" fill="{AMBAR}"/><circle class="tr-ponta" r="9"/></g><rect data-base x="-58" y="328" width="116" height="58" rx="7" fill="url(#carc)" transform="translate(210 0)"/></svg>
<dl class="dro"><div><dt>X</dt><dd data-x>Ø {_("40,0", "40.0")}</dd></div><div><dt>Z</dt><dd data-z>{_("5,0", "5.0")}</dd></div></dl></div>
<div class="sim-torno__c"><p>{_("Programa", "Program")}</p><ol class="gcode" data-codigo tabindex="0" aria-label="{_("Linhas do código G", "G-code lines")}">{cod}</ol><p>{_("Monitor serial", "Serial monitor")}</p><pre role="log" aria-live="off" data-serial tabindex="0" aria-label="{_("Monitor serial", "Serial monitor")}">{serial}</pre></div></div>
<div class="sim-torno__b"><button type="button" class="btn btn--primary" data-b="roda">{_("Executar o programa", "Run the program")}</button><button type="button" class="btn" data-b="passo">{_("Enviar uma linha", "Send one line")}</button><button type="button" class="btn" data-b="zera">{_("Reiniciar", "Reset")}</button></div>
{selo(_("Simulação criada para esta página. Mostra a lógica da comunicação que desenvolvi, em escala simplificada.", "Simulation created for this page. It shows the logic of the communication I developed, at a simplified scale."), "cog")}</div>'''


def comparador(_, a, b, ra, rb, rotulo, w=1100, h=615):
    """Dois quadros sobrepostos; o controle deslizante revela um ou outro. `a` e `b` são HTML (img ou svg)."""
    return (f'<div class="comp" style="--p:50%;aspect-ratio:{w}/{h}"><div class="comp__q">{b}</div><div class="comp__q comp__a">{a}</div>'
            f'<span class="comp__r comp__r--a">{ra}</span><span class="comp__r comp__r--b">{rb}</span><i class="comp__l" aria-hidden="true"></i>'
            f'<input type="range" min="0" max="100" value="50" aria-label="{rotulo}"></div>')


def torno_comparar(_, R):
    im = lambda n, alt: f'<img src="{R}img/projetos/{n}.webp" alt="{alt}" width="1100" height="615" loading="lazy">'
    return ('<figure class="fig">' + comparador(_, im("torno-comparar-3d", _("Modelo 3D do mini torno, feito no Autodesk Inventor", "3D model of the mini lathe, made in Autodesk Inventor")),
            im("torno-prototipo", _("Fotografia do protótipo construído, com painel elétrico e proteção em acrílico", "Photo of the finished prototype, with electrical panel and acrylic guarding")),
            _("Modelo 3D", "3D model"), _("Protótipo real", "Real prototype"), _("Comparar o modelo 3D com o protótipo", "Compare the 3D model with the prototype"))
            + f'<figcaption>{_("Arraste para comparar. À esquerda, o modelo que fiz no Inventor. À direita, a máquina que a equipe construiu.", "Drag to compare. On the left, the model I made in Inventor. On the right, the machine the team built.")}</figcaption></figure>')


ESBOCO = "M60 85H120V70H240V40H330V220H240V190H120V175H60Z"


def filme(_, R):
    q = [("torno-base-3d", 989, 377, _("Modelo da base", "Base model"), _("Motor, placa, torre e carros X e Z no Inventor", "Motor, chuck, turret and X and Z slides in Inventor")),
         ("torno-estrutura", 764, 358, _("Estrutura", "Frame"), _("Base dividida ao meio para o transporte", "Base split in half for transport")),
         ("torno-eixos", 457, 449, _("Eixos X e Z", "X and Z axes"), _("Fusos e guias lineares montados", "Lead screws and linear guides in place")),
         ("torno-torre", 423, 522, _("Torre", "Turret"), _("Quatro posições de ferramenta", "Four tool positions")),
         ("torno-montagem", 1100, 681, _("Montagem", "Assembly"), _("Conjunto antes da pintura", "The machine before painting")),
         ("torno-quadro", 719, 1027, _("Painel", "Panel"), _("Arduino, drivers, fonte e proteções", "Arduino, drivers, power supply and protection")),
         ("torno-painel", 1100, 495, _("Protótipo", "Prototype"), _("Máquina e painel integrados", "Machine and panel integrated"))]
    amp = _("Ampliar imagem", "Enlarge image")
    li = (f'<li><div class="filme__q filme__q--esb"><svg viewBox="40 25 310 235" role="img" aria-label="{_("Esboço cotado da peça de teste", "Dimensioned sketch of the test part")}"><path class="e" d="M44 130H346"/><path class="l" pathLength="1" d="{ESBOCO}"/>'
          f'<path class="c" d="M60 236V246M120 236V246M240 236V246M330 236V246M60 241H330"/><text x="90" y="256">10</text><text x="180" y="256">20</text><text x="285" y="256">15</text><text x="90" y="122">Ø15</text><text x="180" y="122">Ø20</text><text x="285" y="122">Ø30</text></svg></div>'
          f'<p><strong>{_("Esboço", "Sketch")}</strong>{_("A peça de teste, com três diâmetros", "The test part, with three diameters")}</p></li>')
    for n, w, h, t, x in q:
        li += (f'<li><button type="button" class="filme__q{" filme__q--cad" if n == "torno-base-3d" else ""}" data-zoom="{R}img/projetos/{n}.webp" aria-label="{amp}: {t}"><img src="{R}img/projetos/{n}.webp" alt="{t}: {x}" width="{w}" height="{h}" loading="lazy"></button><p><strong>{t}</strong>{x}</p></li>')
    return f'<ol class="filme" tabindex="0" aria-label="{_("Etapas da construção", "Construction stages")}">{li}</ol>'


# ------------------------------------------------------------------ calendário
def _visitas():
    """Mesma simulação do estudo de caso, guardando a semana de cada visita (cliente inteiro)."""
    r = random.Random(27)
    vis = []
    for centro, q in ((9, 16), (24, 13), (43, 17)):
        for _i in range(q):
            vis.append([min(52, max(1, round(r.gauss(centro, 3.2)))), r.choice([1, 1, 2, 2, 3])])
    for _i in range(12):
        vis.append([r.randint(1, 52), r.choice([1, 2])])
    dep = [0] * 53
    for s, c in vis:
        dep[s] += c
    antes, pos = dep[:], [s for s, _c in vis]
    for _p in range(30):
        for i, (s, c) in enumerate(vis):
            dep[pos[i]] -= c
            pos[i] = min(range(max(1, s - 4), min(52, s + 4) + 1), key=lambda w: (dep[w], abs(w - s)))
            dep[pos[i]] += c
    assert sum(antes) == sum(dep) and all(abs(p - s) <= 4 for p, (s, _c) in zip(pos, vis))
    return [(s, p, c) for (s, c), p in zip(vis, pos)], antes, dep


def calendario(_, uid="cal"):
    vis, antes, dep = _visitas()
    ma, md = max(antes), max(dep)
    ya, yd, bl = [0] * 53, [0] * 53, ""
    for s, p, c in sorted(vis):
        bl += f'<i{" class=m" if s != p else ""} style="--x0:{s - 1};--y0:{ya[s]};--x1:{p - 1};--y1:{yd[p]};--c:{c}"></i>'
        ya[s] += c
        yd[p] += c
    vz = lambda v: sum(1 for x in v[1:] if x == 0)
    lin = lambda t, a, b: f"<tr><th scope=row>{t}</th><td>{a}</td><td>{b}</td></tr>"
    return f'''<figure class="cal" data-cal style="--mx:{ma}">
<input type="radio" name="{uid}" id="{uid}-a" checked><input type="radio" name="{uid}" id="{uid}-b">
<div class="cal__t"><label for="{uid}-a">{_("Datas previstas", "Due dates")}</label><label for="{uid}-b">{_("Balanceado", "Balanced")}</label></div>
<div class="cal__g" role="img" aria-label="{_("Gráfico de 52 semanas", "52-week chart")}: {_("o pico cai de", "the peak drops from")} {ma} {_("para", "to")} {md} {_("revisões em uma semana", "overhauls in one week")}">{bl}</div>
<div class="cal__x" aria-hidden="true"><span>{_("Semana", "Week")} 1</span><span>13</span><span>26</span><span>39</span><span>52</span></div>
<table class="cal__n"><thead><tr><td></td><th scope="col">{_("Datas previstas", "Due dates")}</th><th scope="col">{_("Balanceado", "Balanced")}</th></tr></thead><tbody>{lin(_("Pico em uma semana", "Peak in one week"), ma, md)}{lin(_("Semanas sem serviço", "Weeks with no service"), vz(antes), vz(dep))}{lin(_("Total de revisões", "Total overhauls"), sum(antes), sum(dep))}</tbody></table>
<figcaption>{_("Cada bloco é um cliente com todos os seus equipamentos: ele muda de semana inteiro, nunca dividido. Em laranja, os que foram remanejados, no máximo quatro semanas.", "Each block is a customer with all their equipment: it changes week as a whole, never split. In orange, the ones that were moved, by four weeks at most.")}</figcaption>{ficticio(_)}</figure>'''


# --------------------------------------------------------------------- estoque
def prateleiras(_):
    dados = [(40, 6, _("Reduzir", "Reduce"), _("muito acima do uso", "far above usage")), (2, 12, _("Aumentar", "Increase"), _("abaixo do uso", "below usage")),
             (0, 5, _("Incluir", "Add"), _("usado, mas não existia no estoque", "used, but not in stock")), (10, 9, _("Manter", "Keep"), _("próximo do uso", "close to usage"))]
    o = ""
    for i, (e, c, d, x) in enumerate(dados):
        cx = "".join(f'<i class="{"u" if k < min(e, c) else "s" if k < e else "f"}"></i>' for k in range(max(e, c)))
        o += (f'<li><div class="prat__c" aria-hidden="true">{cx}</div><p><strong>{_("Item", "Item")} {i + 1}</strong> {_("estoque", "stock")} {e} · {_("consumo no ano", "yearly use")} {c}</p><p class="prat__d"><b>{d}</b> {x}</p></li>')
    leg = f'<p class="prat__l"><span><i class="u"></i>{_("em uso", "in use")}</span><span><i class="s"></i>{_("excesso", "excess")}</span><span><i class="f"></i>{_("falta", "missing")}</span></p>'
    return f'<figure class="prat"><ul>{o}</ul>{leg}<figcaption>{_("Cada caixa é uma peça. Na prática, a decisão também considerou a necessidade da manutenção.", "Each box is one part. In practice, the decision also considered maintenance needs.")}</figcaption>{ficticio(_)}</figure>'


# --------------------------------------------------------------------- oficina
def _oficina(novo, u):
    pare, piso, pc = ("#dfe7f0", "#8fa3ba", "#c9d5e2") if novo else ("#a79f92", "#6d675f", "#978f82")
    o = f'<svg viewBox="0 0 960 500" aria-hidden="true"><rect width="960" height="360" fill="{pare}"/><rect y="270" width="960" height="90" fill="{pc}"/><rect y="360" width="960" height="140" fill="{piso}"/>'
    # luminária
    luz = "#fff6d8" if novo else "#d9c48f"
    o += f'<path d="M330 0v34M630 0v34" stroke="#475569" stroke-width="4"/><rect x="290" y="34" width="380" height="14" rx="4" fill="{luz}"/>'
    if novo:
        o += f'<path d="M290 48H670L800 360H160Z" fill="#fff" opacity=".22"/><path d="M0 470H960" stroke="{AMBAR}" stroke-width="10"/><path d="M0 360H960" stroke="#5b7088" stroke-width="3"/>'
    else:
        o += ('<path d="M70 60l22 34-14 26 26 40M868 210l-18 30 22 28M480 96l-10 20 14 18" fill="none" stroke="#5d564c" stroke-width="3"/>'
              '<path d="M120 270c30-26 74-20 96 0zM700 90c34-14 66 4 60 34s-52 26-66 8 -14-32 6-42z" fill="#c4bcae"/><path d="M200 420l60 18 30-10 46 24M640 400l40 26 60-8" fill="none" stroke="#4d4841" stroke-width="3"/><ellipse cx="470" cy="452" rx="92" ry="13" fill="#4d4841" opacity=".5"/>')
    # bancada
    tampo, perna = ("#b8793f", "#33445c") if novo else ("#7b5f42", "#4a4a4a")
    o += f'<rect x="110" y="292" width="520" height="20" rx="3" fill="{tampo}"/><path d="M130 312h16v120h-16zM594 312h16v120h-16z" fill="{perna}"/><rect x="420" y="312" width="150" height="86" fill="{perna}"/><path d="M430 324h130v18H430zM430 350h130v18H430zM430 376h130v14H430z" fill="{"#5b7088" if novo else "#5f5f5f"}"/>'
    # morsa e peça em revisão
    o += '<path d="M150 262h62v30h-62zM164 246h14v18h-14zM190 246h14v18h-14zM212 270h26v7h-26z" fill="#4f6076"/><path d="M170 232h30v16h-30z" fill="#aab8c9"/>'
    # ferramentas
    chave = lambda x, y, g, k, cor: f'<g transform="translate({x} {y}) rotate({g}) scale({k})" fill="{cor}"><path d="M-4 0h8v64h-8z"/><path d="M-11-14a11 11 0 1 0 22 0l-6-9v10H-5v-10z"/></g>'
    fenda = lambda x, y, g, cor: f'<g transform="translate({x} {y}) rotate({g})"><rect x="-6" y="-22" width="12" height="28" rx="5" fill="{cor}"/><rect x="-2" y="6" width="4" height="38" fill="#64748b"/></g>'
    if novo:
        o += '<rect x="150" y="84" width="400" height="140" rx="8" fill="#24364f"/>' + "".join(chave(188 + i * 40, 128, 0, 1.05 - i * .1, "#e2e8f0") for i in range(5))
        o += "".join(fenda(404 + i * 36, 132, 0, c) for i, c in enumerate((LARANJA, AMBAR, AZUL, LARANJA)))
        o += '<g fill="none" stroke="#475569" stroke-width="5"><path d="M300 262h50v30h-50z" fill="#e2e8f0"/></g><path d="M310 272h30M310 281h20" stroke="#5b7088" stroke-width="3"/>'
    else:
        o += chave(300, 286, 82, .9, "#6b5d4d") + chave(380, 280, 104, .8, "#6b5d4d") + fenda(500, 282, 96, "#7c4a33") + chave(270, 446, 70, .9, "#574d42")
        o += '<path d="M250 292l60-8 4 8zM520 292l12-24 46 6 4 18z" fill="#d8d0bf"/>'
    # documentação
    est = "#33445c" if novo else "#57524a"
    o += f'<rect x="690" y="120" width="190" height="312" fill="{est}"/><rect x="700" y="130" width="170" height="84" fill="{"#e8eef5" if novo else "#8b8375"}"/><rect x="700" y="226" width="170" height="84" fill="{"#e8eef5" if novo else "#8b8375"}"/><rect x="700" y="322" width="170" height="100" fill="{"#e8eef5" if novo else "#8b8375"}"/>'
    if novo:
        for l, y in enumerate((144, 240, 340)):
            for k in range(7):
                o += f'<rect x="{708 + k * 23}" y="{y}" width="19" height="{70 if l < 2 else 82}" rx="2" fill="{(AZUL, LARANJA, AMBAR)[l]}"/><rect x="{712 + k * 23}" y="{y + 12}" width="11" height="16" fill="#fff"/>'
    else:
        o += '<path d="M706 214l70-10 6 10zM780 214l14-46 60 18-8 28zM706 310l24-52 70 30-10 22zM800 310l60-24 6 24zM704 422l80-30 40 30zM760 398l60-26 44 40-20 10z" fill="#d8d0bf"/><path d="M716 296l60 10M790 182l50 14M730 412l50-14" stroke="#857b6a" stroke-width="3"/>'
    return o + "</svg>"


def oficina(_):
    fr = [(_("Infraestrutura", "Infrastructure"), _("Paredes e piso revitalizados", "Walls and floor renovated")), (_("Ferramentas", "Tools"), _("Orçadas, compradas e renovadas", "Quoted, purchased and renewed")),
          (_("Documentação", "Documentation"), _("Desenhos, procedimentos e documentos organizados", "Drawings, procedures and documents organized"))]
    return ('<figure class="fig">' + comparador(_, _oficina(0, "a"), _oficina(1, "d"), _("Antes", "Before"), _("Depois", "After"), _("Comparar a oficina antes e depois", "Compare the workshop before and after"), 960, 500)
            + '<ul class="tres">' + "".join(f"<li><strong>{a}</strong>{b}</li>" for a, b in fr) + "</ul>"
            + selo(_("Ilustração do que mudou, não uma fotografia. A oficina é uma área interna da empresa.", "Illustration of what changed, not a photograph. The workshop is an internal company area."), "ruler") + "</figure>")


# ----------------------------------------------------------------- IRM e TRF
def _conj(estado):
    """Conjunto mecânico (eixo, mancal e polia) solto, montado ou instalado."""
    d = 24 if estado == 0 else 0
    cor = "#94a3b8" if estado == 0 else AMBAR
    o = f'<svg viewBox="0 0 160 90" aria-hidden="true"><g fill="none" stroke="{cor}" stroke-width="3" stroke-linejoin="round">'
    o += f'<path d="M{34 - d / 3:.0f} 40h92v10h-92z"/><g transform="translate({-d} 0)"><rect x="46" y="24" width="16" height="42" rx="3"/><path d="M46 34h16M46 56h16"/></g><g transform="translate({d} 0)"><rect x="96" y="16" width="20" height="58" rx="3"/><path d="M96 28h20M96 62h20"/></g></g>'
    if estado == 0:
        o += "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{LARANJA}"/><text x="{x}" y="{y + 4}">{n}</text>' for n, x, y in ((1, 30, 12), (2, 80, 26), (3, 130, 10)))
    elif estado == 2:
        o += '<path d="M10 82h140" stroke="#94a3b8" stroke-width="4"/><path d="M50 66v16M58 66v16" stroke="#94a3b8" stroke-width="3"/>'
    return o + "</svg>"


def fluxo_irm(_):
    kit = f'<svg viewBox="0 0 160 90" aria-hidden="true"><g fill="none" stroke="{AMBAR}" stroke-width="3" stroke-linejoin="round"><path d="M30 34h100v44H30zM62 34v-12h36v12M30 52h100M74 48h12v10H74z"/></g></svg>'
    plano = f'<svg viewBox="0 0 160 90" aria-hidden="true"><g fill="none" stroke="{AMBAR}" stroke-width="3" stroke-linejoin="round"><path d="M50 12h60v66H50zM68 6h24v12H68z"/><path d="M60 32l5 5 8-9M60 50l5 5 8-9M60 67l4 4 7-8M82 34h18M82 52h18M82 69h18"/></g></svg>'
    p = [(_conj(0), _("Identificar", "Identify"), _("Registrar os componentes de cada conjunto", "Record the components of each assembly")), (_conj(1), _("Revisar", "Overhaul"), _("Colocar as revisões em ordem de prioridade", "Put the overhauls in priority order")),
         (kit, _("Separar", "Set aside"), _("Deixar os recursos da intervenção à mão", "Keep the intervention resources at hand")), (plano, _("Planejar", "Plan"), _("Definir cada passo antes da parada", "Define each step before the stoppage"))]
    return (f'<figure class="irm"><div class="irm__a"><p>{_("Com o equipamento operando", "While the equipment is running")}</p><ol>' + "".join(f"<li>{s}<strong>{t}</strong><span>{x}</span></li>" for s, t, x in p) + "</ol></div>"
            f'<div class="irm__b"><p>{_("Durante a parada", "During the stoppage")}</p><ol><li>{_conj(2)}<strong>{_("Trocar", "Swap")}</strong><span>{_("O conjunto pronto entra no lugar do que sai", "The ready assembly replaces the one coming out")}</span></li></ol></div>'
            f'<figcaption>{_("Quanto mais trabalho acontece antes, menor fica a parada.", "The more work happens beforehand, the shorter the stoppage.")}</figcaption>'
            + selo(_("Fluxo ilustrativo do método, sem dados da empresa", "Illustrative flow of the method, with no company data"), "ruler") + "</figure>")


# ---------------------------------------------------- outros projetos da indústria
def rotas(_):
    pts = [(40, 150), (96, 92), (160, 128), (214, 58), (276, 96), (330, 48)]
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    return (f'<div class="mini-v mini-v--rota"><svg viewBox="0 0 370 200" aria-hidden="true"><path class="r0" d="M0 60H370M0 120H370M80 0V200M190 0V200M300 0V200"/><path class="r1" d="{d}"/><path class="r2" pathLength="1" d="{d}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="7"/>' for x, y in pts) + f'</svg><p>{_("Contrato, fornecedor e rotas acompanhados juntos", "Contract, supplier and routes tracked together")}</p></div>')


def conferencia(_):
    n = (lambda v: f"{v:,}") if _(0, 1) else (lambda v: f"{v:,}".replace(",", "."))
    li = [("A", 1200, 1200), ("B", 860, 680), ("C", 940, 940)]
    tr = "".join(f'<tr{"" if a == b else " class=dif"}><th scope="row">{_("Lote", "Batch")} {k}</th><td>{n(a) if a == b else f"<s>{n(a)}</s>"}</td><td>{n(b)}</td></tr>' for k, a, b in li)
    return f'<div class="mini-v mini-v--conf"><table><thead><tr><td></td><th scope="col">{_("Apontado", "Recorded")}</th><th scope="col">{_("Conferido", "Checked")}</th></tr></thead><tbody>{tr}</tbody></table>{ficticio(_)}</div>'


def painel(_):
    v = [48, 62, 55, 74, 69, 88]
    b = "".join(f'<i style="--h:{x}%"></i>' for x in v)
    return (f'<div class="mini-v mini-v--bi"><ol><li>Excel</li><li>Power Query</li><li>Power BI</li></ol><div class="bi" aria-hidden="true">{b}</div>'
            f'<p class="celula"><b>B2</b> <span>EQ-002</span> <em>VBA → SAP</em></p>{ficticio(_)}</div>')


# ------------------------------------------------------------------- acadêmicos
def fadiga(_, R):
    c = [(59, 13, _("Motor", "Motor")), (87, 9, _("Painel de comando", "Control panel")), (30, 33, _("Mancais e corpo de prova", "Bearings and specimen")), (43, 66, _("Carga por barra roscada", "Threaded-rod load"))]
    alt = _("Montagem 3D da máquina de ensaio de fadiga, modelada no Autodesk Inventor", "3D assembly of the fatigue testing machine, modeled in Autodesk Inventor")
    return (f'<figure class="prancha"><button type="button" data-zoom="{R}img/projetos/fadiga-montagem-3d.webp" aria-label="{_("Ampliar imagem", "Enlarge image")}: {alt}"><img src="{R}img/projetos/fadiga-montagem-3d.webp" alt="{alt}" width="720" height="590" loading="lazy">'
            + "".join(f'<span style="left:{x}%;top:{y}%" aria-hidden="true">{t}</span>' for x, y, t in c) + "</button></figure>")


def abrasometro(_, R):
    alt = _("Vista explodida do conjunto do abrasômetro, modelada no Autodesk Inventor", "Exploded view of the abrasion tester assembly, modeled in Autodesk Inventor")
    return f'<figure class="prancha prancha--larga"><button type="button" data-zoom="{R}img/projetos/abrasometro-explodida.webp" aria-label="{_("Ampliar imagem", "Enlarge image")}: {alt}"><img src="{R}img/projetos/abrasometro-explodida.webp" alt="{alt}" width="958" height="664" loading="lazy"></button></figure>'


def dosador(_):
    comp = ""
    for i in range(6):
        a, b = math.radians(i * 60 - 118), math.radians(i * 60 - 62)
        comp += f'<path d="M150 150L{150 + 92 * math.cos(a):.1f} {150 + 92 * math.sin(a):.1f}A92 92 0 0 1 {150 + 92 * math.cos(b):.1f} {150 + 92 * math.sin(b):.1f}Z"/>'
        m = math.radians(i * 60 - 90)
        comp += f'<rect class="pil p{i % 3}" x="{150 + 60 * math.cos(m) - 11:.1f}" y="{150 + 60 * math.sin(m) - 6:.1f}" width="22" height="12" rx="6"/>'
    et = [_("O alarme é programado para o horário do remédio.", "The alarm is set for the medication time."), _("O motor de cima gira o divisor até o compartimento certo.", "The upper motor turns the divider to the right compartment."),
          _("O motor de baixo libera o remédio na gaveta.", "The lower motor releases the medication into the drawer."), _("O buzzer toca e o LED avisa que há remédio para tomar.", "The buzzer sounds and the LED shows there is medication to take.")]
    return (f'<figure class="dosador" data-dosador data-etapa="3"><div class="dosador__v"><svg viewBox="0 0 480 330" aria-hidden="true">'
            f'<circle class="base" cx="150" cy="150" r="106"/><g class="disco">{comp}</g><circle class="cubo" cx="150" cy="150" r="17"/><path class="saida" d="M128 262h44v14h-44z"/><path class="guia" d="M150 256V292"/>'
            f'<rect class="gaveta" x="96" y="292" width="108" height="26" rx="5"/><rect class="pil p0 cai" x="139" y="298" width="22" height="12" rx="6"/>'
            f'<g class="placa"><rect x="306" y="66" width="150" height="150" rx="12"/><text class="hora" x="381" y="112">08:00</text><circle class="led" cx="346" cy="158" r="13"/><g class="buz"><path d="M394 150h10l14-11v38l-14-11h-10z"/><path class="onda" d="M426 146c7 8 7 16 0 24M435 140c11 13 11 23 0 36"/></g><text x="346" y="196">LED</text><text x="410" y="196">buzzer</text></g><path class="fio" d="M306 140h-50"/></svg></div>'
            f'<ol class="dosador__e">' + "".join(f"<li>{x}</li>" for x in et) + f'</ol><button type="button" class="btn btn--light">{ic("play")}{_("Simular um horário", "Simulate a dose")}</button>'
            + selo(_("Ilustração do funcionamento. Os desenhos originais do projeto não estão disponíveis.", "Illustration of how it works. The original project drawings are not available."), "ruler") + "</figure>")


# ------------------------------------------------------------------ trajetória
def trajetoria(_, casos):
    """Linha do tempo em escala real: 2019 a 2026."""
    i0, i1 = 2019.5, 2027.0
    e = [("m", 2019.5, 2020.25, "Mitutoyo", _("Aplicação e metrologia", "Application and metrology")), ("g", 2021.08, 2022.75, "Gerdau", _("Engenharia de manutenção", "Maintenance engineering")),
         ("g", 2022.75, 2023.83, "Gerdau", _("Materiais e MRO", "Materials and MRO")), ("g", 2023.83, 2025.08, "Gerdau", "Facilities"), ("g", 2025.08, 2025.75, "Gerdau", _("Produção", "Production")),
         ("s", 2026.5, 2027.0, "Sotreq", _("Planejamento de serviços", "Service planning"))]
    x = lambda a: (a - i0) / (i1 - i0) * 100
    b = "".join(f'<li class="t-{k}" style="--i:{x(a):.2f}%;--w:{x(z) - x(a):.2f}%;--n:{n}"><i></i><p><strong>{t}</strong>{emp}</p></li>' for n, (k, a, z, emp, t) in enumerate(e))
    anos = "".join(f'<span style="left:{x(y):.2f}%">{y}</span>' for y in range(2020, 2027))
    return f'<div class="traj"><ol>{b}</ol><div class="traj__x" aria-hidden="true">{anos}</div></div>'


# ------------------------------------------------------- capas dos estudos de caso
def capa(cid):
    if cid == "calendario":
        _v, a, _d = _visitas()
        return '<svg viewBox="0 0 1040 360" preserveAspectRatio="xMidYMax slice">' + "".join(f'<rect x="{(i - 1) * 20 + 2}" y="{360 - v * 36}" width="16" height="{v * 36}" rx="2"/>' for i, v in enumerate(a) if v) + "</svg>"
    if cid == "estoque":
        r = random.Random(4)
        return '<svg viewBox="0 0 1040 360" preserveAspectRatio="xMidYMid slice">' + "".join(f'<rect class="{r.choice("aaabc")}" x="{x * 40 + 4}" y="{y * 40 + 4}" width="32" height="32" rx="4"/>' for x in range(26) for y in range(9) if r.random() < .8) + "</svg>"
    if cid == "irm":
        return ('<svg viewBox="0 0 1040 360" preserveAspectRatio="xMidYMid slice"><g transform="translate(700 180)"><path d="M-420-16H320V16H-420z"/><path d="M-300-70h50V70h-50zM-300-36h50M-300 36h50M-90-130h70v260h-70zM-90-84h70M-90 84h70M150-70h50V70h-50zM150-36h50M150 36h50"/>'
                '<path class="c" d="M-275-70v-60M-55-130v-34M175-70v-60M-275-130H175"/></g></svg>')
    # oficina: mecânica de precisão
    t = "".join(f'<path d="M{300 + i * 12} 214v{34 if i % 10 == 0 else 26 if i % 5 == 0 else 16}"/>' for i in range(60))
    return f'<svg viewBox="0 0 1040 360" preserveAspectRatio="xMidYMid slice"><path d="M180 150H1060V214H180zM180 150V60h64l36 90M180 214v110l44-34v-76M560 128h150v108H560zM560 150V74h40l24 54M560 236v74l36-28v-46"/>{t}</svg>'


# Âncora de cada projeto na página inicial, em português e em inglês
ANCORA = {k: (lambda _, a=a, b=b: _(a, b)) for k, a, b in (
    ("meridian", "meridian", "meridian"), ("torno", "torno", "lathe"), ("calendario", "calendario", "calendar"), ("estoque", "estoque", "inventory"), ("oficina", "oficina", "workshop"), ("irm", "irm", "irm"),
    ("transporte", "transporte", "transportation"), ("apontamentos", "apontamentos", "records"), ("dashboards", "dashboards", "dashboards"), ("fadiga", "fadiga", "fatigue"), ("abrasometro", "abrasometro", "abrasion"),
    ("dosador", "dosador", "dispenser"), ("miller", "miller-minute", "miller-minute"), ("alimentar", "controle-alimentar", "nutrition-tracker"), ("sirene", "sirene", "sirene"))}
