"""Blocos visuais dos estudos de caso. Exemplos de sistemas corporativos usam só dados fictícios."""
import random


def ic(n):
    return f'<svg class="ico" aria-hidden="true"><use href="#i-{n}"/></svg>'


def ficticio(_):
    return f'<p class="ficticio">{ic("sparkles")}{_("Dados fictícios, criados para esta página", "Fictitious data, created for this page")}</p>'


def foto(R, arq, w, h, alt, ampliar):
    return (f'<figure class="foto"><button type="button" class="foto__btn" data-zoom="{R}img/projetos/{arq}" aria-label="{ampliar}: {alt}">'
            f'<img src="{R}img/projetos/{arq}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></button><figcaption>{alt}</figcaption></figure>')


def meridian(_, R):
    col = lambda i, t, itens, k="": f'<li class="arq__col {k}"><p class="arq__t">{ic(i)}{t}</p><ul>' + "".join(f"<li>{x}</li>" for x in itens) + "</ul></li>"
    arq = (f'<figure class="bloco"><h3>{_("Arquitetura funcional", "Functional architecture")}</h3><ol class="arq">'
           + col("file-code", _("Entradas", "Inputs"), [_("Planilhas Excel", "Excel spreadsheets"), _("Consultas no SAP", "SAP queries")])
           + col("sliders", _("Regras", "Rules"), [_("Organização dos dados", "Data organization"), _("Validações", "Validation")])
           + col("users", _("Decisão humana", "Human decision"), [_("Conferência", "Review"), _("Acompanhamento", "Supervision")], "is-key")
           + col("zap", _("Ações", "Actions"), [_("Etapas no SAP", "Steps in SAP"), _("Propostas e planilhas", "Proposals and spreadsheets")])
           + f'</ol><figcaption>{_("Visão simplificada. As ações no SAP são sempre supervisionadas por uma pessoa.", "Simplified view. Actions in SAP are always supervised by a person.")}</figcaption></figure>')
    linhas = [("EQ-001", _("Cliente A", "Customer A"), _("Revisão anual", "Annual overhaul"), "ok"), ("EQ-002", _("Cliente A", "Customer A"), _("Inspeção", "Inspection"), "ok"),
              ("EQ-003", _("Cliente B", "Customer B"), "—", "erro"), ("EQ-004", _("Cliente C", "Customer C"), _("Preventiva", "Preventive"), "ok")]
    trs = "".join(f'<tr data-r="{r}"><td>{a}</td><td>{b}</td><td>{c}</td><td class="demo__st" data-ok="{_("Validado", "Validated")}" data-erro="{_("Falta o tipo de serviço", "Service type missing")}" data-feito="{_("Concluído", "Done")}" data-fora="{_("Fora do lote", "Left out")}">{_("Aguardando", "Waiting")}</td></tr>' for a, b, c, r in linhas)
    msgs = [_("Quatro solicitações carregadas da planilha.", "Four requests loaded from the spreadsheet."),
            _("Validação concluída: 3 prontas e 1 com dado faltando. O sistema para e espera a sua decisão.", "Validation complete: 3 ready and 1 with missing data. The system stops and waits for your decision."),
            _("Você autorizou. As 3 solicitações válidas foram executadas e a outra ficou separada para correção.", "You approved. The 3 valid requests were executed and the other was set aside for correction.")]
    bts = [_("Validar os dados", "Validate the data"), _("Autorizar a execução", "Approve execution"), _("Recomeçar", "Start over")]
    dd = "".join(f' data-m{i}="{m}"' for i, m in enumerate(msgs)) + "".join(f' data-b{i}="{b}"' for i, b in enumerate(bts))
    demo = (f'<div class="bloco"><h3>{_("Experimente a automação supervisionada", "Try the supervised automation")}</h3>'
            f'<div class="demo" data-demo{dd}><div class="window-bar" aria-hidden="true"><span></span><span></span><span></span><p>{_("simulação", "simulation")}</p></div>'
            f'<div class="tab-rolar" tabindex="0" role="region" aria-label="{_("Solicitações da simulação", "Simulation requests")}"><table><thead><tr><th>{_("Equipamento", "Equipment")}</th><th>{_("Cliente", "Customer")}</th><th>{_("Serviço", "Service")}</th><th>{_("Situação", "Status")}</th></tr></thead><tbody>{trs}</tbody></table></div>'
            f'<div class="demo__pe"><p aria-live="polite">{msgs[0]}</p><button type="button" class="btn btn--primary">{bts[0]}</button></div></div>{ficticio(_)}</div>')
    passos = [_("Lendo dados da planilha Excel", "Reading data from the Excel sheet"), _("Abrindo a transação no SAP", "Opening the SAP transaction"), _("Preenchendo os campos", "Filling in the fields"), _("Validando as informações", "Validating the information"), _("Etapa concluída", "Step completed")]
    lis = "".join(f'<li style="--i:{i}">{ic("check")}<span>{p}</span></li>' for i, p in enumerate(passos))
    midia = (f'<figure class="media-slot" data-media="{R}media/automacao-sap" data-label="{_("Vídeo da automação supervisionada no SAP", "Video of the supervised SAP automation")}">'
             f'<div class="media-slot__head"><h3>{_("Automação supervisionada no SAP", "Supervised SAP automation")}</h3></div><div class="media-slot__frame"><div class="window-bar" aria-hidden="true"><span></span><span></span><span></span><p>automacao-sap</p></div>'
             f'<div class="media-slot__content"><div class="media-placeholder"><span class="media-placeholder__tag">{_("Ilustração", "Illustration")}</span><ol class="auto-steps">{lis}</ol></div></div></div>'
             f'<figcaption>{_("Sequência de uma automação que lê uma planilha Excel e executa etapas no SAP, com acompanhamento de uma pessoa.", "Sequence of an automation that reads an Excel spreadsheet and runs steps in SAP, followed by a person.")}</figcaption></figure>')
    return arq + demo + midia


PY = '''import serial

def enviarArduino(comando: str):
    arduino.write(comando.encode())
    arduino.flush()

def esperaArduino():
    msg = str(arduino.readline())
    return msg[2:-5]

for linha in codigo_g:
    enviarArduino(linha)
    esperaArduino() # %s'''
CPP = '''void loop() {
  while (Serial.available() == 0) {}
  String linha_comando = Serial.readString();
  linha_comando.trim();
  // %s
  executaLinha(linha_comando);
  Serial.println(&quot;Ok&quot;);
}'''


def torno(_, R):
    amp = _("Ampliar imagem", "Enlarge image")
    est = [("file-code", _("Código G", "G-code"), _("gerado na simulação CAM", "generated in the CAM simulation"), 0), ("monitor", _("Interface Python", "Python interface"), _("PyQt5 · envia linha a linha", "PyQt5 · sends line by line"), 1),
           ("cable", _("Serial USB", "USB serial"), _("comando → “Ok”", "command → “Ok”"), 1), ("cpu", _("Arduino em C++", "Arduino in C++"), _("interpreta e gera os pulsos", "interprets and pulses"), 1), ("cog", _("Motores de passo", "Stepper motors"), _("eixos X, Z e torre", "X, Z axes and turret"), 0)]
    pipe = (f'<div class="bloco bloco--escuro pipeline"><h3>{_("Como o código chega à máquina", "How the code reaches the machine")}</h3><ol class="pipeline__steps">'
            + "".join(f'<li{" class=is-mine" if m else ""}>{ic(i)}<strong>{a}</strong><small>{b}</small></li>' for i, a, b, m in est)
            + f'</ol><p class="pipeline__legend"><span></span>{_("Etapas que desenvolvi", "Steps I developed")}</p></div>')
    P = "M60 85H120V70H240V40H330V220H240V190H120V175H60Z"
    abas = [_("Esboço", "Sketch"), _("Modelo 3D", "3D model"), _("Montagem", "Assembly"), _("Protótipo", "Prototype")]
    img = [("torno-modelo-3d", 993, 460, _("Modelo 3D do mini torno CNC com a carenagem, feito no Autodesk Inventor", "3D model of the mini CNC lathe with its enclosure, made in Autodesk Inventor"), ""),
           ("torno-base-3d", 989, 377, _("Base do mini torno CNC com motor, placa, torre de ferramentas e carros X e Z, modelada no Autodesk Inventor", "Mini CNC lathe base with motor, chuck, tool turret and X and Z slides, modeled in Autodesk Inventor"), ""),
           ("torno-prototipo", 1100, 615, _("Protótipo do mini torno CNC construído, com painel elétrico e proteção em acrílico", "The finished mini CNC lathe prototype, with electrical panel and acrylic guarding"), " cad__stage--photo")]
    cad = (f'<figure class="cad" data-cad><div class="cad__bar"><span class="cad__logo" aria-hidden="true">I</span><p>Autodesk Inventor · {_("mini-torno-cnc.iam", "mini-cnc-lathe.iam")}</p></div><div class="cad__tabs">'
           + "".join(f'<button type="button" class="cad__tab{" is-active" if i == 0 else ""}" data-go="{i}" aria-pressed="{"true" if i == 0 else "false"}">{a}</button>' for i, a in enumerate(abas))
           + f'''</div><div class="cad__viewport"><div class="cad__stage is-active" data-stage="0"><svg class="sketch" viewBox="0 0 400 260" role="img" aria-label="{_("Esboço da peça de teste, com três diâmetros: 15, 20 e 30 milímetros", "Sketch of the test piece, with three diameters: 15, 20 and 30 millimeters")}">
<defs><linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd8e3"/><stop offset=".45" stop-color="#f8fafc"/><stop offset="1" stop-color="#94a3b8"/></linearGradient></defs>
<line class="sk-center" x1="36" y1="130" x2="356" y2="130"/><path class="sk-fill" fill="url(#metal)" d="{P}"/><path class="sk-line" pathLength="1" d="{P}"/>
<g class="sk-dim"><path d="M60 236V246M120 236V246M240 236V246M330 236V246M60 241H330"/><text x="90" y="256">10</text><text x="180" y="256">20</text><text x="285" y="256">15</text><text x="72" y="122">Ø15</text><text x="164" y="122">Ø20</text><text x="268" y="122">Ø30</text></g></svg></div>'''
           + "".join(f'<div class="cad__stage{k}" data-stage="{i + 1}"><img src="{R}img/projetos/{n}.webp" alt="{a}" width="{w}" height="{h}" loading="lazy"></div>' for i, (n, w, h, a, k) in enumerate(img))
           + f'</div><figcaption>{_("Do esboço ao protótipo: o mini torno que modelei no Inventor e que a equipe construiu.", "From sketch to prototype: the mini lathe I modeled in Inventor and the team built.")}</figcaption></figure>')
    cod = (f'<figure class="code" data-code><div class="code__bar" aria-hidden="true"><span></span><span></span><span></span><p>{_("torno-cnc", "cnc-lathe")} · Visual Studio Code</p></div>'
           f'<div class="code__tabs"><button type="button" class="code__tab is-active" data-tab="0" aria-pressed="true">interface.py</button><button type="button" class="code__tab" data-tab="1" aria-pressed="false">torno.ino</button></div>'
           f'<pre class="code__editor" tabindex="0" aria-label="{_("Código-fonte", "Source code")}"><code class="code__src">{PY % _("aguarda o &quot;Ok&quot;", "wait for &quot;Ok&quot;")}</code><code class="code__src" hidden>{CPP % _("interpreta a linha e move os eixos", "interpret the line and move the axes")}</code></pre>'
           f'<div class="code__term"><p>{_("MONITOR SERIAL", "SERIAL MONITOR")} · COM3 · 9600</p><pre data-term data-tool="Ferramenta 1 definida"></pre></div>'
           f'<figcaption>{_("Trechos simplificados do código do TCC: a interface envia o código G e o Arduino responde “Ok” a cada linha.", "Simplified excerpts of the capstone code: the interface sends the G-code and the Arduino replies “Ok” to each line.")}</figcaption></figure>')
    a, b = 8920.70, 18353.09
    m = lambda v: ("R$ " + f"{v:,.2f}") if _(0, 1) else ("R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    custo = (f'<figure class="bloco custo"><h3>{_("Comparação de custos (estimativa de 2022)", "Cost comparison (2022 estimate)")}</h3><dl>'
             f'<div><dt>{_("Protótipo da equipe, em materiais", "Team prototype, materials")}</dt><dd><span class="barra is-nosso" style="--v:{a / b * 100:.1f}%"></span><b>{m(a)}</b></dd></div>'
             f'<div><dt>{_("Mini torno CNC comercial", "Commercial mini CNC lathe")}</dt><dd><span class="barra" style="--v:100%"></span><b>{m(b)}</b></dd></div></dl>'
             f'<figcaption>{_("O valor do protótipo soma os orçamentos mecânico, elétrico e do acrílico. Não inclui mão de obra nem horas de projeto, portanto não é um preço de venda.", "The prototype figure adds up the mechanical, electrical and acrylic budgets. It does not include labor or design hours, so it is not a selling price.")}</figcaption></figure>')
    fs = [("torno-prototipo", 1100, 615, _("Protótipo final do mini torno CNC", "Final mini CNC lathe prototype")), ("torno-painel", 1100, 495, _("Painel elétrico aberto ao lado da máquina", "Open electrical panel next to the machine")),
          ("torno-estrutura", 764, 358, _("Estrutura e base, divididas ao meio para o transporte", "Frame and base, split in half for transport")), ("torno-eixos", 457, 449, _("Eixos X e Z com fusos e guias", "X and Z axes with lead screws and guides")),
          ("torno-torre", 423, 522, _("Torre de ferramentas com 4 posições", "Tool turret with 4 positions")), ("torno-montagem", 1100, 681, _("Montagem antes da pintura", "Assembly before painting")),
          ("torno-usinagem", 1100, 628, _("Interior depois da pintura", "Interior after painting")), ("torno-quadro", 719, 1027, _("Interior do painel elétrico", "Inside the electrical panel"))]
    gal = f'<div class="bloco bloco--livre"><h3>{_("Fotos da construção", "Construction photos")}</h3><div class="fotos">' + "".join(foto(R, n + ".webp", w, h, alt, amp) for n, w, h, alt in fs) + "</div></div>"
    return pipe + f'<div class="studio">{cad}{cod}</div>' + gal + custo


def tabela(titulo, cab, linhas, legenda, _, fict=True):
    th = "".join(f'<th scope="col">{c}</th>' for c in cab)
    tr = "".join('<tr><th scope="row">' + l[0] + "</th>" + "".join(f"<td>{c}</td>" for c in l[1:]) + "</tr>" for l in linhas)
    return (f'<figure class="bloco"><h3>{titulo}</h3><div class="tab-rolar" tabindex="0" role="region" aria-label="{titulo}"><table class="tab"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
            f'<figcaption>{legenda}</figcaption>{ficticio(_) if fict else ""}</figure>')


def irm(_, R):
    s, n = f'<span class="sim">{ic("check")}{_("Sim", "Yes")}</span>', f'<span class="nao">{_("Não", "No")}</span>'
    return tabela(_("Como um conjunto fica pronto para a intervenção", "How an assembly becomes ready for the intervention"),
                  [_("Conjunto", "Assembly"), _("Componentes identificados", "Components identified"), _("Revisado", "Overhauled"), _("Recursos separados", "Resources ready"), _("Próxima ação", "Next action")],
                  [[_("Conjunto A", "Assembly A"), s, s, s, _("Pronto para a parada", "Ready for the stoppage")], [_("Conjunto B", "Assembly B"), s, n, s, _("Priorizar a revisão", "Prioritize the overhaul")], [_("Conjunto C", "Assembly C"), n, n, n, _("Registrar os componentes", "Record the components")]],
                  _("O tempo de parada diminui quando toda a preparação acontece antes dela.", "Downtime falls when all the preparation happens before it."), _)


def oficina(_, R):
    return tabela(_("As três frentes do projeto", "The three fronts of the project"), [_("Frente", "Front"), _("Antes", "Before"), _("Depois", "After")],
                  [[_("Infraestrutura", "Infrastructure"), _("Paredes e piso precisavam de reforma", "Walls and floor needed renovation"), _("Paredes e piso revitalizados", "Renovated walls and floor")],
                   [_("Ferramentas", "Tools"), _("Desatualizadas", "Outdated"), _("Novas ferramentas compradas", "New tools purchased")],
                   [_("Documentação", "Documentation"), _("Sem organização", "Unorganized"), _("Desenhos, procedimentos e documentos organizados", "Drawings, procedures and documents organized")]],
                  _("As fotos do ambiente não são publicadas por se tratar de uma área interna da empresa.", "Photos of the workshop are not published because it is an internal company area."), _, False)


def estoque(_, R):
    d = [(_("Item 1", "Item 1"), 40, 6, _("Reduzir", "Reduce")), (_("Item 2", "Item 2"), 2, 12, _("Aumentar", "Increase")), (_("Item 3", "Item 3"), 0, 5, _("Incluir no estoque", "Add to inventory")), (_("Item 4", "Item 4"), 10, 9, _("Manter", "Keep"))]
    b = lambda v, k: f'<span class="mini {k}" style="--n:{v / 40:.2f}"></span><b>{v}</b>'
    return tabela(_("Do consumo à decisão", "From consumption to decision"), [_("Material", "Material"), _("Em estoque", "In stock"), _("Consumo no ano", "Yearly consumption"), _("Decisão", "Decision")],
                  [[n, b(e, "is-a"), b(c, "is-b"), f"<strong>{x}</strong>"] for n, e, c, x in d],
                  _("Exemplo simplificado. Na prática, a decisão também passa pela criticidade da peça e pelo alinhamento com a manutenção.", "Simplified example. In practice, the decision also depends on how critical the part is and on agreement with maintenance."), _)


def _simular():
    """Distribui visitas fictícias: clientes concentrados em três épocas, janela de ±4 semanas."""
    r = random.Random(27)
    vis = []
    for centro, q in ((9, 16), (24, 13), (43, 17)):
        for _i in range(q):
            vis.append([min(52, max(1, round(r.gauss(centro, 3.2)))), r.choice([1, 1, 2, 2, 3])])
    for _i in range(12):
        vis.append([r.randint(1, 52), r.choice([1, 2])])
    antes = [0] * 53
    for s, c in vis:
        antes[s] += c
    pos = [s for s, _c in vis]
    dep = antes[:]
    for _p in range(30):
        for i, (s, c) in enumerate(vis):
            dep[pos[i]] -= c
            pos[i] = min(range(max(1, s - 4), min(52, s + 4) + 1), key=lambda w: (dep[w], abs(w - s)))
            dep[pos[i]] += c
    assert sum(antes) == sum(dep) and all(abs(p - s) <= 4 for p, (s, _c) in zip(pos, vis))
    return antes[1:], dep[1:]


def calendario(_, R):
    a, d = _simular()
    mx = max(a)
    sem = _("Semana", "Week")
    rev = _("revisões", "overhauls")

    def painel(t, v, k):
        barras = "".join(f'<i style="--h:{x / mx * 100:.0f}%" data-dica="{sem} {i + 1}: {x} {rev}"></i>' for i, x in enumerate(v))
        return (f'<div class="semanas {k}"><p><strong>{t}</strong> {_("pico de", "peak of")} {max(v)} {_("revisões em uma semana", "overhauls in one week")}</p>'
                f'<div class="semanas__b" role="img" aria-label="{t}: {_("pico de", "peak of")} {max(v)} {rev}">{barras}</div><div class="semanas__x" aria-hidden="true"><span>{sem} 1</span><span>26</span><span>52</span></div></div>')
    linhas = "".join(f'<tr><th scope="row">{i + 1}</th><td>{x}</td><td>{y}</td></tr>' for i, (x, y) in enumerate(zip(a, d)))
    A, D = _("Nas datas previstas", "On the due dates"), _("Balanceado", "Balanced")
    return (f'<figure class="bloco" data-dicas><h3>{_("O efeito do balanceamento", "The effect of balancing")}</h3>{painel(A, a, "")}{painel(D, d, "is-depois")}'
            f'<figcaption>{_("As mesmas", "The same")} {sum(a)} {_("revisões, movidas no máximo quatro semanas e sem separar os equipamentos de um cliente.", "overhauls, moved by four weeks at most and without splitting a customer’s equipment.")}</figcaption>'
            f'<details class="dados"><summary>{_("Ver os números da simulação", "See the simulation numbers")}</summary><div class="tab-rolar" tabindex="0" role="region" aria-label="{_("Números da simulação", "Simulation numbers")}"><table class="tab"><thead><tr><th scope="col">{sem}</th><th scope="col">{A}</th><th scope="col">{D}</th></tr></thead><tbody>{linhas}</tbody></table></div></details>{ficticio(_)}</figure>')


EVIDENCIAS = dict(meridian=meridian, torno=torno, irm=irm, oficina=oficina, estoque=estoque, calendario=calendario)
