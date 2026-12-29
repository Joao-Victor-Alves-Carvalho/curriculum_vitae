"""Textos do portfólio, em português e inglês, lado a lado.

Para mudar um texto: edite o par _("português", "English") e rode
    python3 fonte/gerar.py
Não edite os .html da raiz diretamente: eles são gerados a partir daqui.
"""

EMAIL = "jvictor.alves.carvalho@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jo%C3%A3o-victor-alves-carvalho-48811b179/"
FONE = "5511959412747"
PDF = "docs/curriculo-joao-victor-alves-carvalho.pdf"
FOTO = "img/joao-victor.jpg"  # para trocar a foto, substitua este arquivo (quadrado, 800 px ou mais)
SITE = "https://joao-victor-alves-carvalho.github.io/curriculum_vitae/"


def dados(_):
    d = {}

    # ---------------------------------------------------------------- status
    # Situação do projeto: chave -> (rótulo, explicação)
    d["status"] = {
        "entregue": (_("Concluído", "Completed"), _("trabalho realizado e entregue", "work carried out and delivered")),
        "piloto": (_("Fase piloto", "Pilot phase"), _("funciona em testes supervisionados, sem implantação definitiva", "works in supervised tests, not fully deployed")),
        "proposta": (_("Proposta", "Proposal"), _("planejamento elaborado, com execução futura", "plan prepared, to be carried out in the future")),
        "prototipo": (_("Protótipo acadêmico", "Academic prototype"), _("construído em equipe durante os estudos", "built by a team during studies")),
        "academico": (_("Projeto acadêmico", "Academic project"), _("projetado em equipe, sem construção registrada", "designed by a team, with no recorded build")),
        "pessoal": (_("Uso pessoal, em evolução", "Personal use, evolving"), _("aplicativo que uso e continuo melhorando", "app I use and keep improving")),
        "dev": (_("Em desenvolvimento", "In development"), _("ainda não está completo", "not complete yet")),
    }
    # Natureza de cada resultado
    d["natureza"] = {
        "alcancado": _("Alcançado", "Achieved"),
        "teste": _("Teste técnico", "Technical test"),
        "estimado": _("Estimado", "Estimated"),
        "limite": _("Limitação", "Limitation"),
        "aberto": _("Em aberto", "Open"),
    }

    # ------------------------------------------------------------ apresentação
    d["cargo"] = _("Engenheiro Mecânico", "Mechanical Engineer")
    d["foco"] = _("Manutenção, processos e automação", "Maintenance, processes and automation")
    d["frase"] = _("A engenharia me ensinou a compreender sistemas. A tecnologia me permite transformá-los.",
                   "Engineering taught me to understand systems. Technology lets me transform them.")
    d["lead"] = _("Tenho experiência em planejamento de manutenção e processos industriais, com foco na integração entre engenharia, dados e automação para solucionar problemas operacionais.",
                  "I have experience in maintenance planning and industrial processes, focused on bringing engineering, data and automation together to solve operational problems.")
    d["fatos"] = [("map-pin", _("São Paulo, SP", "São Paulo, Brazil")),
                  ("briefcase", _("Planejador de Serviços (PCM) na Sotreq", "Service Planner (Maintenance Planning) at Sotreq")),
                  ("car", _("CNH B, disponível para viagens", "Driver's license, available to travel"))]
    d["pilares"] = [
        ("wrench", _("Engenharia", "Engineering"), _("Manutenção e confiabilidade", "Maintenance and reliability")),
        ("sliders", _("Gestão", "Management"), _("Planejamento e melhoria de processos", "Planning and process improvement")),
        ("cpu", _("Tecnologia", "Technology"), _("Software, dados e automação", "Software, data and automation")),
    ]

    # ------------------------------------------------------------------ sobre
    d["sobre"] = [
        _("Sou Engenheiro Mecânico (UNIP) e Técnico em Mecatrônica (SENAI). Comecei na metrologia, passei quase cinco anos na Gerdau e hoje planejo serviços de manutenção de grupos geradores na Sotreq.",
          "I am a Mechanical Engineer (UNIP) and Mechatronics Technician (SENAI). I started in metrology, spent almost five years at Gerdau and now plan generator set maintenance services at Sotreq."),
        _("Na Gerdau, trabalhei com manutenção, materiais, Facilities e produção. Por isso conheço o equipamento, o estoque que o mantém funcionando, o contrato que o sustenta e o indicador que mostra se tudo vai bem.",
          "At Gerdau I worked in maintenance, materials, facilities and production. That is why I know the equipment, the inventory that keeps it running, the contract that supports it and the KPI that shows whether all is well."),
        _("Quando encontro um processo ineficiente, estudo como ele funciona e construo uma solução: às vezes é um estoque reorganizado, às vezes uma oficina revitalizada, às vezes um software.",
          "When I find an inefficient process, I study how it works and build a solution: sometimes a reorganized inventory, sometimes a revitalized workshop, sometimes a piece of software."),
    ]
    d["objetivo"] = _("Quero unir engenharia e tecnologia em uma posição de:", "I want to bring engineering and technology together in a role in:")
    d["objetivos"] = [_("Engenharia de manutenção e confiabilidade", "Maintenance and reliability engineering"),
                      _("PCM e gestão de ativos", "Maintenance planning and asset management"),
                      _("Melhoria de processos industriais", "Industrial process improvement"),
                      _("Automação e transformação digital", "Automation and digital transformation")]
    d["futuro"] = _("Nos próximos anos, quero assumir responsabilidades técnicas maiores e liderar projetos de melhoria operacional.",
                    "In the coming years, I want to take on greater technical responsibility and lead operational improvement projects.")

    # ----------------------------------------------------------- estudos de caso
    irmao = _("Este portfólio não apresenta indicadores numéricos deste projeto.", "This portfolio does not present numerical indicators for this project.")
    d["casos"] = {
        "meridian": dict(
            slug=_("meridian", "meridian"), icone="monitor", status="piloto",
            meta=_("Sotreq · 2026", "Sotreq · 2026"),
            titulo=_("Meridian: sistema de planejamento operacional", "Meridian: operational planning system"),
            curto="Meridian",
            resumo=_("Software desktop que reúne informações de equipamentos, clientes e atendimentos e executa etapas repetitivas no SAP com supervisão humana.",
                     "A desktop application that brings together equipment, customer and service information and runs repetitive SAP steps under human supervision."),
            fatos=[(_("Papel", "Role"), _("Idealizador e desenvolvedor", "Creator and developer")),
                   (_("Contexto", "Context"), _("Planejamento de serviços de manutenção", "Maintenance service planning")),
                   (_("Pilares", "Pillars"), _("Engenharia, gestão e tecnologia", "Engineering, management and technology"))],
            contexto=_("Planejar serviços de manutenção de grupos geradores exige conciliar clientes, equipes técnicas, equipamentos, prazos e propostas comerciais. Cada decisão depende de informações que ficam em lugares diferentes.",
                       "Planning maintenance services for generator sets means balancing customers, technical teams, equipment, deadlines and commercial proposals. Each decision depends on information kept in different places."),
            problema=[_("Informações operacionais espalhadas entre sistemas e planilhas.", "Operational information scattered across systems and spreadsheets."),
                      _("Atividades repetitivas no SAP.", "Repetitive tasks in SAP."),
                      _("Planejamento com muitas etapas manuais.", "A planning process with many manual steps.")],
            objetivos=[_("Centralizar as informações de equipamentos, clientes e atendimentos.", "Centralize equipment, customer and service information."),
                       _("Reduzir o trabalho manual nas etapas repetitivas.", "Reduce manual work in repetitive steps."),
                       _("Manter a decisão final com quem planeja.", "Keep the final decision with the planner.")],
            contribuicao=[_("Idealizei o sistema a partir das dificuldades que encontrei na rotina de planejamento.", "I conceived the system from the difficulties I found in the planning routine."),
                          _("Defini as regras de negócio e a arquitetura funcional.", "I defined the business rules and the functional architecture."),
                          _("Desenvolvi a aplicação e apresentei a iniciativa à liderança.", "I developed the application and presented the initiative to management.")],
            etapas=[(_("Regras de negócio", "Business rules"), _("Transformei a rotina de planejamento em regras claras: o que entra, o que precisa ser conferido e o que cada etapa produz.", "I turned the planning routine into clear rules: what comes in, what must be checked and what each step produces.")),
                    (_("Interface e integração com Excel", "Interface and Excel integration"), _("Criei a interface desktop e a leitura e o tratamento das planilhas usadas no dia a dia.", "I built the desktop interface and the reading and processing of the spreadsheets used every day.")),
                    (_("Propostas comerciais", "Commercial proposals"), _("Desenvolvi funções para elaborar propostas a partir das informações já reunidas.", "I developed features that prepare proposals from the information already gathered.")),
                    (_("Automações supervisionadas no SAP", "Supervised SAP automations"), _("O sistema lê e interage com o SAP em etapas específicas, e uma pessoa acompanha a execução.", "The system reads from and interacts with SAP in specific steps, and a person follows the execution.")),
                    (_("Validações e testes", "Validation and testing"), _("Incluí conferências antes das ações e uma bateria de testes automatizados para mudar o código com segurança.", "I added checks before actions and an automated test suite so the code can change safely."))],
            tags=["Python", "PyQt6", "SAP GUI Scripting", "Excel", "Playwright", _("Git e GitHub", "Git and GitHub")],
            resultados=[("alcancado", _("Aplicação funcional em fase piloto, com autorização da liderança para continuar.", "A working application in the pilot phase, with management approval to continue.")),
                        ("teste", _("3.048 testes automatizados aprovados e nenhuma falha na rodada de 22/10/2026. O número mede a estabilidade do software, não o ganho na operação.", "3,048 automated tests passed with no failures in the October 22, 2026 run. This number measures software stability, not operational gains.")),
                        ("aberto", _("O ganho de tempo na rotina ainda não tem medição consolidada.", "The time saved in the routine has no consolidated measurement yet."))],
            estado=_("O Meridian está em fase piloto. Ele ainda não é um sistema implantado de forma definitiva na empresa.", "Meridian is in the pilot phase. It is not yet a fully deployed system at the company."),
        ),
        "torno": dict(
            slug=_("mini-torno-cnc", "mini-cnc-lathe"), icone="cog", status="prototipo",
            meta=_("TCC · Engenharia Mecânica · UNIP · 2022", "Capstone · Mechanical Engineering · UNIP · 2022"),
            titulo=_("Mini torno CNC para fins didáticos", "Mini CNC lathe for teaching"),
            curto=_("Mini torno CNC", "Mini CNC lathe"),
            resumo=_("Protótipo de um torno CNC portátil e de baixo custo para aulas, com software em Python que conversa com um Arduino em C++ para mover a máquina.",
                     "A prototype of a portable, low-cost CNC lathe for the classroom, with Python software that talks to an Arduino in C++ to move the machine."),
            fatos=[(_("Papel", "Role"), _("Integração software e hardware, modelagem 3D", "Software and hardware integration, 3D modeling")),
                   (_("Contexto", "Context"), _("Trabalho de conclusão de curso, em equipe", "Undergraduate capstone project, in a team")),
                   (_("Pilares", "Pillars"), _("Engenharia e tecnologia", "Engineering and technology"))],
            contexto=_("Muitos estudantes de engenharia se formam sem contato com máquinas CNC, porque o equipamento é caro e exige infraestrutura. O TCC partiu dessa falta.",
                       "Many engineering students graduate without ever working with CNC machines, because the equipment is expensive and needs infrastructure. The capstone project started from this gap."),
            problema=[_("Tornos CNC comerciais custam caro para instituições de ensino.", "Commercial CNC lathes are expensive for schools."),
                      _("Em máquinas fechadas, o aluno não vê os componentes trabalhando.", "On enclosed machines, students cannot see the components at work."),
                      _("Um torno convencional fica fixo na oficina, longe da sala de aula.", "A conventional lathe stays fixed in the workshop, away from the classroom.")],
            objetivos=[_("Construir um mini torno CNC de baixo custo, com os componentes visíveis.", "Build a low-cost mini CNC lathe with visible components."),
                       _("Torná-lo portátil, para que o professor possa levá-lo de uma turma para outra. A estrutura foi dividida ao meio para facilitar o transporte.", "Make it portable, so a teacher can take it from one class to another. The frame was split in half to make transport easier."),
                       _("Proteger o operador sem esconder a máquina, tomando a NR-12 como referência.", "Protect the operator without hiding the machine, using Brazil's NR-12 machine safety standard as a reference.")],
            contribuicao=[_("<strong>Integração Python e C++:</strong> fiz manualmente a comunicação serial entre a interface em Python (PyQt5) e o código em C++ do Arduino.", "<strong>Python and C++ integration:</strong> I hand-built the serial communication between the Python (PyQt5) interface and the Arduino C++ code."),
                          _("<strong>Modelagem 3D:</strong> modelei a máquina completa no Autodesk Inventor.", "<strong>3D modeling:</strong> I modeled the complete machine in Autodesk Inventor."),
                          _("<strong>Trabalho da equipe:</strong> pesquisa, dimensionamento dos componentes, compra dos materiais, construção da estrutura, montagem e simulação de usinagem.", "<strong>Team work:</strong> research, component sizing, material purchasing, frame construction, assembly and machining simulation.")],
            etapas=[(_("Dimensionamento e modelo 3D", "Sizing and 3D model"), _("A equipe calculou os motores e o acionamento, e o modelo no Inventor definiu as medidas de cada conjunto.", "The team sized the motors and drive, and the Inventor model set the dimensions of each assembly.")),
                    (_("Estrutura e movimentação", "Frame and motion"), _("Estrutura soldada em metalon, eixos X e Z com fusos e guias lineares e uma torre com quatro ferramentas.", "Welded steel tube frame, X and Z axes with lead screws and linear guides, and a turret with four tools.")),
                    (_("Painel elétrico", "Electrical panel"), _("Arduino, drivers dos motores de passo, fonte e proteções reunidos em um quadro de comando.", "Arduino, stepper motor drivers, power supply and protection devices gathered in a control cabinet.")),
                    (_("Comunicação entre software e máquina", "Communication between software and machine"), _("A interface carrega o código G e envia uma linha por vez. O Arduino interpreta a linha, gera os pulsos dos motores e responde “Ok” para liberar a próxima.", "The interface loads the G-code and sends one line at a time. The Arduino interprets the line, generates the motor pulses and replies “Ok” to release the next one.")),
                    (_("Preparação da máquina", "Machine setup"), _("A interface guia a referência de cada ferramenta e permite mover os eixos e girar a torre manualmente.", "The interface guides the referencing of each tool and allows manual jogging of the axes and turret."))],
            tags=["Python", "PyQt5", "pyserial", "C++", "Arduino", _("Código G", "G-code"), "Autodesk Inventor", _("Motores de passo NEMA 23", "NEMA 23 stepper motors")],
            resultados=[("alcancado", _("Protótipo construído, com software, painel elétrico, eixos e torre de ferramentas integrados.", "Prototype built, with software, electrical panel, axes and tool turret integrated.")),
                        ("teste", _("Repetibilidade considerada satisfatória pela equipe nos testes do sistema de eixos.", "Repeatability rated satisfactory by the team in the axis system tests.")),
                        ("estimado", _("Custo de R$ 8.920,70 em materiais, cerca de 51% abaixo dos R$ 18.353,09 de um mini torno CNC comercial usado na comparação (preços de 2022).", "Material cost of R$ 8,920.70, about 51% below the R$ 18,353.09 of the commercial mini CNC lathe used for comparison (2022 prices).")),
                        ("limite", _("O inversor de frequência do motor principal veio com defeito de fábrica. O sistema de eixos, que é independente, funcionou.", "The variable frequency drive of the main motor had a factory defect. The axis system, which is independent, worked."))],
            estado=_("Protótipo acadêmico concluído em 2022. As proteções foram projetadas com a NR-12 como referência, sem laudo formal de conformidade.", "Academic prototype completed in 2022. The guards were designed with NR-12 as a reference, without a formal conformity assessment."),
        ),
        "irm": dict(
            slug=_("planos-irm-trf", "rapid-maintenance-plans"), icone="zap", status="entregue",
            meta=_("Gerdau · Engenharia de Manutenção", "Gerdau · Maintenance Engineering"),
            titulo=_("Implantação de planos de IRM e TRF", "Rapid maintenance intervention plans (IRM and TRF)"),
            curto=_("Planos de IRM e TRF", "IRM and TRF plans"),
            resumo=_("Estruturação das intervenções rápidas de manutenção e organização dos conjuntos sobressalentes que elas exigem.",
                     "Structuring of rapid maintenance interventions and organization of the spare assemblies they require."),
            fatos=[(_("Papel", "Role"), _("Estagiário de Engenharia de Manutenção (PCM)", "Maintenance Engineering Intern (Maintenance Planning)")),
                   (_("Período da função", "Role period"), _("fev/2021 – out/2022", "Feb 2021 – Oct 2022")),
                   (_("Pilares", "Pillars"), _("Engenharia e gestão", "Engineering and management"))],
            contexto=_("Em uma parada, o tempo depende de o conjunto reserva estar revisado, identificado e disponível. A Intervenção Rápida de Manutenção (IRM) prepara tudo isso antes.",
                       "During a stoppage, time depends on the spare assembly being overhauled, identified and available. A Rapid Maintenance Intervention (IRM, in Portuguese) prepares all of this beforehand."),
            problema=[_("As intervenções rápidas precisavam de estrutura.", "Rapid interventions needed structure."),
                      _("Os conjuntos sobressalentes precisavam ser organizados.", "The spare assemblies needed organizing."),
                      _("Havia revisões pendentes.", "There were pending overhauls.")],
            objetivos=[_("Ter planos definidos para as intervenções.", "Have defined plans for the interventions."),
                       _("Saber quais componentes formam cada conjunto.", "Know which components make up each assembly."),
                       _("Colocar as revisões em ordem de prioridade.", "Put the overhauls in order of priority.")],
            contribuicao=[_("Implantei os planos de IRM e TRF na área de Planejamento e Controle de Manutenção.", "I implemented the IRM and TRF plans in the maintenance planning and control area."),
                          _("Organizei no sistema os componentes de cada conjunto.", "I organized each assembly's components in the system."),
                          _("Priorizei as revisões e organizei os recursos das intervenções.", "I prioritized the overhauls and organized the resources for the interventions.")],
            etapas=[(_("Organizar os conjuntos", "Organize the assemblies"), _("Registro dos componentes que pertencem a cada conjunto sobressalente.", "Recording the components that belong to each spare assembly.")),
                    (_("Priorizar as revisões", "Prioritize the overhauls"), _("Definição da ordem das revisões pendentes.", "Setting the order of the pending overhauls.")),
                    (_("Preparar os recursos", "Prepare the resources"), _("Organização do que cada intervenção precisa antes da parada.", "Organizing what each intervention needs before the stoppage.")),
                    (_("Implantar os planos", "Implement the plans"), _("Planos de IRM e TRF incorporados ao planejamento da manutenção.", "IRM and TRF plans incorporated into maintenance planning."))],
            tags=[_("PCM", "Maintenance planning"), _("Sobressalentes", "Spare parts"), "SAP"],
            resultados=[("alcancado", _("Intervenções estruturadas, conjuntos organizados e revisões priorizadas.", "Structured interventions, organized assemblies and prioritized overhauls.")),
                        ("alcancado", _("Contribuição para reduzir o tempo de parada e aumentar a confiabilidade dos equipamentos.", "Contribution to reducing downtime and increasing equipment reliability."))],
            nota=irmao,
            estado=_("Trabalho concluído durante o estágio. Ao final dele, fui efetivado na empresa.", "Work completed during the internship, after which I was hired by the company."),
        ),
        "oficina": dict(
            slug=_("oficina-mecanica-precisao", "precision-mechanics-workshop"), icone="factory", status="entregue",
            meta=_("Gerdau · Engenharia de Manutenção", "Gerdau · Maintenance Engineering"),
            titulo=_("Reestruturação da oficina de mecânica de precisão", "Precision mechanics workshop overhaul"),
            curto=_("Oficina de mecânica de precisão", "Precision mechanics workshop"),
            resumo=_("Revitalização do setor de revisão interna de componentes: infraestrutura, ferramentas e documentação técnica.",
                     "Revitalization of the in-house component overhaul area: infrastructure, tools and technical documentation."),
            fatos=[(_("Papel", "Role"), _("Estagiário de Engenharia de Manutenção (PCM)", "Maintenance Engineering Intern (Maintenance Planning)")),
                   (_("Período da função", "Role period"), _("fev/2021 – out/2022", "Feb 2021 – Oct 2022")),
                   (_("Pilares", "Pillars"), _("Engenharia e gestão", "Engineering and management"))],
            contexto=_("A oficina de mecânica de precisão revisa internamente os componentes usados na manutenção. A qualidade desse serviço depende do espaço, das ferramentas e da documentação à disposição.",
                       "The precision mechanics workshop overhauls the components used in maintenance in-house. The quality of this service depends on the space, tools and documentation available."),
            problema=[_("Infraestrutura que precisava ser revitalizada.", "Infrastructure in need of renovation."),
                      _("Ferramentas desatualizadas.", "Outdated tools."),
                      _("Documentação técnica dos conjuntos sem organização.", "Unorganized technical documentation for the assemblies.")],
            objetivos=[_("Entregar um espaço adequado à revisão de componentes.", "Deliver a suitable space for component overhauls."),
                       _("Renovar as ferramentas.", "Renew the tools."),
                       _("Deixar desenhos e procedimentos fáceis de consultar.", "Make drawings and procedures easy to consult.")],
            contribuicao=[_("Desenvolvi o projeto em conjunto com um mecânico.", "I developed the project together with a mechanic."),
                          _("Pedi orçamentos aos fornecedores e comprei as ferramentas.", "I requested quotes from suppliers and purchased the tools."),
                          _("Acompanhei as melhorias até a entrega e organizei a documentação técnica.", "I followed the improvements through to delivery and organized the technical documentation.")],
            etapas=[(_("Projeto com quem usa", "Design with the user"), _("Definição das necessidades junto com o mecânico da oficina.", "Defining the needs together with the workshop mechanic.")),
                    (_("Orçamento e compra", "Quotes and purchasing"), _("Contato com fornecedores e aquisição das novas ferramentas.", "Contact with suppliers and purchase of the new tools.")),
                    (_("Infraestrutura", "Infrastructure"), _("Revitalização das paredes e do piso.", "Renovation of the walls and floor.")),
                    (_("Documentação", "Documentation"), _("Organização dos desenhos, dos procedimentos e dos documentos dos conjuntos.", "Organization of drawings, procedures and assembly documents."))],
            tags=[_("Gestão de projeto", "Project management"), _("Fornecedores", "Suppliers"), _("Documentação técnica", "Technical documentation")],
            resultados=[("alcancado", _("Oficina entregue revitalizada, com ferramentas novas e documentação organizada.", "Workshop delivered renovated, with new tools and organized documentation.")),
                        ("alcancado", _("Resultado bem recebido pela equipe de manutenção.", "Well received by the maintenance team."))],
            nota=irmao,
            estado=_("Projeto entregue durante o estágio.", "Project delivered during the internship."),
        ),
        "estoque": dict(
            slug=_("estoque-sobressalentes", "spare-parts-inventory"), icone="package", status="entregue",
            meta=_("Gerdau · Materiais e MRO", "Gerdau · Materials and MRO"),
            titulo=_("Reestruturação do estoque de sobressalentes", "Spare parts inventory restructuring"),
            curto=_("Estoque de sobressalentes", "Spare parts inventory"),
            resumo=_("Revisão das quantidades em estoque com base no consumo, para que a manutenção encontre a peça certa quando precisa.",
                     "Review of stock levels based on consumption, so that maintenance finds the right part when it is needed."),
            fatos=[(_("Papel", "Role"), _("Assistente de Materiais", "Materials Assistant")),
                   (_("Período da função", "Role period"), _("out/2022 – nov/2023", "Oct 2022 – Nov 2023")),
                   (_("Pilares", "Pillars"), _("Engenharia e gestão", "Engineering and management"))],
            contexto=_("O estoque de MRO e sobressalentes sustenta a manutenção. Peça em excesso ocupa espaço e capital, e peça em falta prolonga a parada.",
                       "MRO and spare parts inventory supports maintenance. Excess parts take up space and capital, and missing parts prolong downtime."),
            problema=[_("Materiais em excesso.", "Excess materials."),
                      _("Componentes em quantidade insuficiente.", "Components in insufficient quantities."),
                      _("Itens necessários que não existiam no estoque.", "Necessary items missing from inventory.")],
            objetivos=[_("Ajustar as quantidades ao consumo real.", "Match quantities to actual consumption."),
                       _("Incluir o que faltava e retirar o que não fazia sentido manter.", "Add what was missing and remove what made no sense to keep."),
                       _("Aumentar a disponibilidade de componentes para a manutenção.", "Increase component availability for maintenance.")],
            contribuicao=[_("Conduzi a revisão individualmente, do levantamento ao ajuste.", "I led the review on my own, from survey to adjustment."),
                          _("Alinhei as mudanças com a liderança e as equipes de manutenção.", "I aligned the changes with management and the maintenance teams.")],
            etapas=[(_("Levantamento", "Survey"), _("Balanço dos materiais existentes.", "Stocktaking of the existing materials.")),
                    (_("Análise de consumo", "Consumption analysis"), _("Comparação entre o que havia em estoque e o que a manutenção usava.", "Comparison between what was in stock and what maintenance used.")),
                    (_("Classificação", "Classification"), _("Identificação de excessos, faltas e itens ausentes.", "Identification of excesses, shortages and missing items.")),
                    (_("Ajuste", "Adjustment"), _("Inclusão e retirada de peças, com o alinhamento das áreas.", "Adding and removing parts, in agreement with the areas involved."))],
            tags=[_("Análise de consumo", "Consumption analysis"), _("Estoque MRO", "MRO inventory"), "SAP"],
            resultados=[("alcancado", _("Estoque mais adequado às necessidades da manutenção e maior disponibilidade de componentes.", "Inventory better matched to maintenance needs and higher component availability.")),
                        ("alcancado", _("Melhora de indicadores de manutenção.", "Improved maintenance KPIs."))],
            nota=irmao,
            estado=_("Revisão concluída no período em que atuei na área de materiais.", "Review completed during my time in the materials area."),
        ),
        "calendario": dict(
            slug=_("calendario-manutencao-2027", "maintenance-calendar-2027"), icone="calendar", status="proposta",
            meta=_("Sotreq · Planejamento de serviços · 2026", "Sotreq · Service planning · 2026"),
            titulo=_("Calendário anual de manutenção 2027", "2027 annual maintenance calendar"),
            curto=_("Calendário de manutenção 2027", "2027 maintenance calendar"),
            resumo=_("Proposta que distribui as revisões anuais pelas 52 semanas de 2027, equilibrando a demanda e respeitando os prazos.",
                     "A proposal that spreads the annual overhauls over the 52 weeks of 2027, balancing demand and meeting deadlines."),
            fatos=[(_("Papel", "Role"), _("Planejador de Serviços (PCM)", "Service Planner (Maintenance Planning)")),
                   (_("Horizonte", "Horizon"), _("52 semanas de 2027", "52 weeks of 2027")),
                   (_("Pilares", "Pillars"), _("Gestão e engenharia", "Management and engineering"))],
            contexto=_("As revisões anuais dos equipamentos tendem a se concentrar em algumas épocas do ano. Isso sobrecarrega as equipes em certas semanas e deixa folga em outras.",
                       "Annual equipment overhauls tend to cluster at certain times of the year. This overloads the teams in some weeks and leaves slack in others."),
            problema=[_("Distribuir as revisões anuais ao longo de 2027.", "Spread the annual overhauls throughout 2027."),
                      _("Equilibrar a demanda de serviços entre as semanas.", "Balance service demand between weeks."),
                      _("Respeitar os prazos de manutenção de cada equipamento.", "Meet the maintenance deadline of each machine.")],
            objetivos=[_("Ter uma visão do ano inteiro antes de ele começar.", "Have a view of the whole year before it begins."),
                       _("Reduzir picos de demanda.", "Reduce demand peaks."),
                       _("Atender os equipamentos de um mesmo cliente na mesma semana.", "Service each customer's equipment in the same week.")],
            contribuicao=[_("Defini os critérios de distribuição e de balanceamento.", "I defined the distribution and balancing criteria."),
                          _("Simulei cenários e montei o calendário em Excel.", "I simulated scenarios and built the calendar in Excel.")],
            etapas=[(_("Tolerância", "Tolerance"), _("Cada revisão pode ser marcada até 30 dias antes ou depois da data prevista.", "Each overhaul can be scheduled up to 30 days before or after its due date.")),
                    (_("Agrupamento", "Grouping"), _("Equipamentos de um mesmo cliente ficam na mesma semana.", "Equipment from the same customer stays in the same week.")),
                    (_("Balanceamento", "Balancing"), _("As revisões vão para as semanas com menos carga dentro da tolerância.", "Overhauls move to the least loaded weeks within the tolerance.")),
                    (_("Calendário", "Calendar"), _("O resultado é consolidado em um calendário anual em Excel.", "The result is consolidated in an annual calendar in Excel."))],
            tags=[_("Planejamento", "Planning"), "Excel", _("Balanceamento de demanda", "Demand balancing")],
            resultados=[("alcancado", _("Proposta de calendário elaborada para as 52 semanas, dentro das restrições definidas.", "Calendar proposal prepared for all 52 weeks, within the defined constraints.")),
                        ("aberto", _("Os ganhos só poderão ser medidos com a execução em 2027.", "Gains can only be measured once it is carried out in 2027."))],
            estado=_("Proposta elaborada em 2026 para execução em 2027.", "Proposal prepared in 2026, to be carried out in 2027."),
        ),
    }
    d["ordem_casos"] = ["meridian", "torno", "irm", "oficina", "estoque", "calendario"]

    # ------------------------------------------------------- cenas da página inicial (V3)
    # Cada bloco: lista de (rótulo, texto), sempre visível, sem precisar abrir nada.
    PB, MI, SO, RE, ES = _("Problema", "Problem"), _("Minha contribuição", "My contribution"), _("Solução", "Solution"), _("Resultado", "Result"), _("Estado atual", "Current status")
    d["cenas"] = {
        "meridian": [(PB, _("Informações espalhadas entre sistemas e planilhas, e muitas etapas manuais e repetitivas no SAP.", "Information scattered across systems and spreadsheets, and many manual, repetitive steps in SAP.")),
                     (MI, _("Idealizei o sistema, defini as regras de negócio e a arquitetura e desenvolvi a aplicação.", "I conceived the system, defined the business rules and architecture and developed the application.")),
                     (SO, _("Um software desktop que reúne os dados, confere antes de agir e executa etapas no SAP com uma pessoa no comando.", "A desktop application that gathers the data, checks before acting and runs SAP steps with a person in charge.")),
                     (ES, _("Aplicação funcional em fase piloto, com autorização da liderança para continuar. O ganho de tempo ainda não foi medido.", "A working application in the pilot phase, with management approval to continue. Time savings have not been measured yet."))],
        "torno": [(PB, _("Tornos CNC são caros e ficam presos à oficina. Muitos estudantes se formam sem ver um funcionar.", "CNC lathes are expensive and stay in the workshop. Many students graduate without seeing one work.")),
                  (SO, _("Um torno portátil, com os componentes à vista, comandado por um programa que conversa com a máquina linha a linha.", "A portable lathe with visible components, controlled by a program that talks to the machine line by line.")),
                  (RE, _("Protótipo construído, com software, painel, eixos e torre integrados. O sistema de eixos funcionou. O inversor do motor principal veio com defeito de fábrica.", "Prototype built, with software, panel, axes and turret integrated. The axis system worked. The main motor drive had a factory defect."))],
        "torno_eu": [_("Fiz manualmente a integração entre a interface em Python e o Arduino em C++.", "I hand-built the integration between the Python interface and the Arduino in C++."), _("Modelei a máquina completa no Autodesk Inventor.", "I modeled the complete machine in Autodesk Inventor.")],
        "torno_equipe": [_("Pesquisa, dimensionamento dos componentes e compra dos materiais.", "Research, component sizing and material purchasing."), _("Construção da estrutura, montagem e simulação de usinagem.", "Frame construction, assembly and machining simulation.")],
        "calendario": [(PB, _("As revisões anuais se acumulam em algumas épocas: equipes sobrecarregadas em umas semanas e folga em outras.", "Annual overhauls pile up at certain times: teams overloaded in some weeks and idle in others.")),
                       (MI, _("Defini os critérios, simulei cenários e montei o calendário em Excel.", "I defined the criteria, simulated scenarios and built the calendar in Excel.")),
                       (ES, _("Proposta elaborada em 2026. Os ganhos só poderão ser medidos com a execução em 2027.", "Proposal prepared in 2026. Gains can only be measured once it is carried out in 2027."))],
        "regras": [("52", _("semanas no horizonte de planejamento", "weeks in the planning horizon")), (_("± 30 dias", "± 30 days"), _("de tolerância em torno da data prevista", "of tolerance around the due date")), (_("1 visita", "1 visit"), _("para todos os equipamentos do mesmo cliente", "for all equipment from the same customer"))],
        "estoque": [(PB, _("Peças em excesso ocupavam espaço e capital. Outras faltavam ou nem existiam no estoque.", "Excess parts took up space and capital. Others were short or not in stock at all.")),
                    (MI, _("Conduzi a revisão sozinho: levantei o estoque, comparei com o consumo e ajustei as quantidades com a liderança e a manutenção.", "I led the review on my own: I surveyed the stock, compared it with consumption and adjusted the quantities with management and maintenance.")),
                    (RE, _("Maior disponibilidade de componentes e melhora de indicadores de manutenção.", "Higher component availability and improved maintenance KPIs."))],
        "oficina": [(PB, _("O setor que revisa componentes internamente tinha paredes e piso desgastados, ferramentas desatualizadas e documentos sem organização.", "The area that overhauls components in-house had worn walls and floor, outdated tools and unorganized documents.")),
                    (MI, _("Desenvolvi o projeto com um mecânico, pedi orçamentos, comprei as ferramentas e acompanhei até a entrega.", "I developed the project with a mechanic, requested quotes, purchased the tools and followed it through to delivery.")),
                    (RE, _("Oficina entregue e bem recebida pela equipe de manutenção.", "Workshop delivered and well received by the maintenance team."))],
        "irm": [(PB, _("As intervenções rápidas precisavam de estrutura, e havia conjuntos reserva com revisão pendente.", "Rapid interventions needed structure, and some spare assemblies had pending overhauls.")),
                (MI, _("Implantei os planos de Intervenção Rápida de Manutenção (IRM) e de TRF, organizei os componentes no sistema e priorizei as revisões.", "I implemented the Rapid Maintenance Intervention (IRM) and TRF plans, organized the components in the system and prioritized the overhauls.")),
                (RE, _("Contribuição para reduzir o tempo de parada e aumentar a confiabilidade dos equipamentos.", "Contribution to reducing downtime and increasing equipment reliability."))],
        "apps": {
            "miller": [_("Conversas com personagens em situações reais", "Conversations with characters in real situations"), _("Repetição espaçada, escuta, fala e escrita", "Spaced repetition, listening, speaking and writing"), _("Inglês, com francês e italiano em construção", "English, with French and Italian under construction")],
            "alimentar": [_("Metas que mudam com o treino do dia", "Targets that change with the day’s training"), _("Calorias, macros, vitaminas e minerais", "Calories, macros, vitamins and minerals"), _("Plano da semana e lista de compras", "Weekly plan and shopping list")],
            "sirene": [_("Partituras em cascata, com teclado MIDI ou na tela", "Falling-note scores, with a MIDI or on-screen keyboard"), _("Afinador e exercícios de voz pelo microfone", "Tuner and voice exercises using the microphone"), _("Aulas de teoria e percepção", "Theory and ear-training lessons")],
        },
    }

    # -------------------------------------------------------------- experiência
    P = lambda *ids: ids
    d["experiencia"] = [
        dict(empresa="Sotreq S.A.", local=_("São Paulo, SP", "São Paulo, Brazil"), periodo=_("jul/2026 – atual", "Jul 2026 – present"),
             resumo="", cargos=[
            dict(cargo=_("Planejador de Serviços (PCM)", "Service Planner (Maintenance Planning)"), quando=_("jul/2026 – atual", "Jul 2026 – present"),
                 itens=[_("Planejo e programo a manutenção de grupos geradores: inspeções, preventivas, corretivas e emergências.", "I plan and schedule generator set maintenance: inspections, preventive, corrective and emergency work."),
                        _("Elaboro propostas técnico-comerciais, acompanho ordens de serviço e programo as equipes técnicas.", "I prepare technical and commercial proposals, follow work orders and schedule the technical teams."),
                        _("Faço a ponte entre clientes e as áreas técnica, comercial e operacional.", "I connect customers with the technical, sales and operations teams.")],
                 projetos=P("meridian", "calendario"))]),
        dict(empresa="Gerdau Aços Longos", local=_("São Paulo e Guarulhos, SP", "São Paulo and Guarulhos, Brazil"), periodo=_("fev/2021 – out/2025", "Feb 2021 – Oct 2025"),
             resumo=_("Quatro funções em quatro áreas: do estágio em manutenção à análise de produção.", "Four roles in four areas: from maintenance intern to production analyst."), cargos=[
            dict(cargo=_("Analista de Produção", "Production Analyst"), quando=_("fev/2025 – out/2025", "Feb 2025 – Oct 2025"),
                 itens=[_("Validei apontamentos de produção e corrigi divergências no SAP e nas listas técnicas.", "I validated production records and corrected discrepancies in SAP and in the bills of materials."),
                        _("Criei materiais de treinamento e relatórios de indicadores para a liderança.", "I created training materials and KPI reports for management.")],
                 projetos=P("apontamentos")),
            dict(cargo=_("Analista Administrativo (Facilities)", "Administrative Analyst (Facilities)"), quando=_("nov/2023 – fev/2025", "Nov 2023 – Feb 2025"),
                 itens=[_("Administrei contratos e equipes terceirizadas de limpeza, portaria, restaurante, transporte e manutenção civil.", "I managed contracts and outsourced teams for cleaning, security, cafeteria, transportation and building maintenance."),
                        _("Controlei indicadores e custos e atuei na redução de custos das rotas de transporte.", "I tracked KPIs and costs and worked on reducing transportation route costs.")],
                 projetos=P("transporte")),
            dict(cargo=_("Assistente de Materiais", "Materials Assistant"), quando=_("out/2022 – nov/2023", "Oct 2022 – Nov 2023"),
                 itens=[_("Cuidei do estoque de MRO e sobressalentes: recebimento, inventários rotativos, compras e componentes em reparo.", "I managed MRO and spare parts inventory: receiving, cycle counts, purchasing and components under repair."),
                        _("Cobri atividades do PCM em alguns períodos.", "I covered maintenance planning activities at certain times.")],
                 projetos=P("estoque")),
            dict(cargo=_("Estagiário de Engenharia de Manutenção (PCM)", "Maintenance Engineering Intern (Maintenance Planning)"), quando=_("fev/2021 – out/2022", "Feb 2021 – Oct 2022"),
                 itens=[_("Planejei preventivas e corretivas, controlei ordens de serviço e acompanhei a execução em campo.", "I planned preventive and corrective work, tracked work orders and followed execution in the field."),
                        _("Monitorei MTBF, MTTR, backlog e cumprimento da programação. Fui efetivado ao fim do estágio.", "I monitored MTBF, MTTR, backlog and schedule compliance. I was hired at the end of the internship.")],
                 projetos=P("irm", "oficina"))]),
        dict(empresa="Mitutoyo Sul Americana", local=_("Suzano, SP", "Suzano, Brazil"), periodo=_("jul/2019 – abr/2020", "Jul 2019 – Apr 2020"),
             resumo="", cargos=[
            dict(cargo=_("Estagiário de Engenharia de Aplicação", "Application Engineering Intern"), quando=_("jul/2019 – abr/2020", "Jul 2019 – Apr 2020"),
                 itens=[_("Dei suporte técnico a clientes e à equipe comercial em sistemas de medição 1D, 2D e 3D.", "I gave technical support to customers and the sales team on 1D, 2D and 3D measuring systems."),
                        _("Fiz demonstrações, treinamentos e relatórios técnicos, incluindo máquinas de medição por coordenadas.", "I carried out demonstrations, training sessions and technical reports, including coordinate measuring machines.")],
                 projetos=P())]),
    ]

    # --------------------------------------------------------- portfólio completo
    d["filtros"] = [("todos", _("Todos", "All")), ("industria", _("Indústria", "Industry")), ("software", _("Software e dados", "Software and data")),
                    ("academico", _("Acadêmicos", "Academic")), ("pessoal", _("Aplicativos pessoais", "Personal apps"))]
    c = d["casos"]
    PA, ACAO, RES = _("Problema", "Problem"), _("O que fiz", "What I did"), _("Resultado", "Result")
    DES, EQ, MC = _("Desafio", "Challenge"), _("Solução da equipe", "Team solution"), _("Minha contribuição", "My contribution")

    def caso(i, cats):
        x = c[i]
        return dict(id=i, cats=cats, icone=x["icone"], titulo=x["titulo"], meta=x["meta"], status=x["status"], caso=i,
                    linhas=[(_("Resumo", "Summary"), x["resumo"]), (RES, x["resultados"][0][1])], tags=x["tags"])

    d["portfolio"] = [
        caso("meridian", "industria software"), caso("calendario", "industria"), caso("irm", "industria"), caso("oficina", "industria"), caso("estoque", "industria"),
        dict(id="transporte", cats="industria", icone="truck", status="entregue", meta=_("Gerdau · Facilities", "Gerdau · Facilities"),
             titulo=_("Redução de custos nas rotas de transporte", "Transportation route cost reduction"),
             linhas=[(PA, _("Os custos do transporte corporativo, um dos serviços terceirizados de Facilities, precisavam cair.", "The cost of corporate transportation, one of the outsourced facilities services, needed to come down.")),
                     (ACAO, _("Atuei na gestão do contrato e do fornecedor e nas iniciativas de redução de custos das rotas.", "I worked on managing the contract and supplier and on the route cost reduction initiatives.")),
                     (RES, _("Redução dos custos de transporte. Este portfólio não apresenta o valor da economia.", "Reduced transportation costs. This portfolio does not present the amount saved."))],
             tags=[_("Contratos", "Contracts"), _("Custos", "Costs"), _("Fornecedores", "Suppliers")]),
        dict(id="apontamentos", cats="industria software", icone="clipboard", status="entregue", meta=_("Gerdau · Produção", "Gerdau · Production"),
             titulo=_("Correção de apontamentos e listas técnicas", "Production records and bill of materials correction"),
             linhas=[(PA, _("Apontamentos incorretos e listas técnicas desatualizadas geravam inconsistências no sistema.", "Incorrect production records and outdated bills of materials caused inconsistencies in the system.")),
                     (ACAO, _("Conferi e validei os apontamentos, corrigi as divergências no SAP e criei materiais de treinamento para os operadores.", "I checked and validated the records, corrected the discrepancies in SAP and created training materials for operators.")),
                     (RES, _("Dados de produção mais confiáveis para os relatórios da liderança.", "More reliable production data for management reports."))],
             tags=["SAP", _("Dados de produção", "Production data"), _("Treinamento", "Training")]),
        dict(id="dashboards", cats="software", icone="chart", status="entregue", meta=_("Dados e automação", "Data and automation"),
             titulo=_("Dashboards em Power BI e automações em Excel", "Power BI dashboards and Excel automations"),
             linhas=[(PA, _("Informações operacionais em planilhas, atualizadas à mão e difíceis de visualizar.", "Operational information in spreadsheets that were updated by hand and hard to visualize.")),
                     (ACAO, _("Criei um dashboard em Power BI alimentado por Excel, tratei dados com Power Query e escrevi macros em VBA, incluindo scripts SAP executados pelo Excel com parâmetros das células.", "I built a Power BI dashboard fed by Excel, cleaned data with Power Query and wrote VBA macros, including SAP scripts run from Excel with cell parameters.")),
                     (RES, _("Dashboard funcional publicado online.", "A working dashboard published online."))],
             tags=["Power BI", "VBA", "Power Query"]),
        caso("torno", "academico software"),
        dict(id="fadiga", cats="academico", icone="activity", status="academico", meta=_("APS · Engenharia Mecânica · UNIP · 2021", "Supervised project · Mechanical Engineering · UNIP · 2021"),
             titulo=_("Máquina de ensaio de fadiga por flexão rotativa", "Rotating bending fatigue testing machine"),
             img=("fadiga-montagem-3d.webp", 720, 590, _("Montagem 3D da máquina de ensaio de fadiga, modelada no Autodesk Inventor", "3D assembly of the fatigue testing machine, modeled in Autodesk Inventor")),
             linhas=[(DES, _("Projetar uma máquina de ensaio de fadiga tomando a ASTM E466 como referência.", "Design a fatigue testing machine using ASTM E466 as a reference.")),
                     (EQ, _("Dimensionamos motor, eixos, mancais, sistema de carga e estrutura. A carga é aplicada por barra roscada trapezoidal, a base do motor aciona uma chave quando o corpo de prova rompe e um sensor magnético conta os ciclos.", "We sized the motor, shafts, bearings, loading system and structure. The load is applied by a trapezoidal threaded rod, the motor base trips a switch when the specimen breaks and a magnetic sensor counts the cycles.")),
                     (MC, _("Fiz a modelagem 3D da máquina no Autodesk Inventor.", "I did the 3D modeling of the machine in Autodesk Inventor.")),
                     (RES, _("Projeto completo, com desenhos e orçamento de materiais.", "A complete design, with drawings and a materials budget."))],
             tags=["Autodesk Inventor", _("Dimensionamento", "Machine sizing"), _("Sensor magnético", "Magnetic sensor")]),
        dict(id="abrasometro", cats="academico", icone="disc", status="academico", meta=_("APS · Engenharia Mecânica · UNIP · 2020", "Supervised project · Mechanical Engineering · UNIP · 2020"),
             titulo=_("Abrasômetro com rebolo de carbeto de silício", "Abrasion tester with silicon carbide wheel"),
             img=("abrasometro-explodida.webp", 958, 664, _("Vista explodida do conjunto do abrasômetro, modelada no Autodesk Inventor", "Exploded view of the abrasion tester assembly, modeled in Autodesk Inventor")),
             linhas=[(DES, _("Projetar um abrasômetro de custo acessível, tomando a ASTM G65 como referência.", "Design an affordable abrasion tester using ASTM G65 as a reference.")),
                     (EQ, _("Usamos um rebolo de carbeto de silício no lugar do de borracha. Em vez de motorredutor com inversor (cerca de R$ 2.300), adotamos um motor de 1 cv com redução por polias até 200 rpm.", "We used a silicon carbide wheel instead of a rubber one. Instead of a gearmotor with an inverter (around R$ 2,300), we chose a 1 hp motor with a pulley reduction down to 200 rpm.")),
                     (MC, _("Fiz a modelagem 3D do equipamento no Autodesk Inventor.", "I did the 3D modeling of the equipment in Autodesk Inventor.")),
                     (RES, _("Projeto e orçamento com fornecedores definidos para a fabricação.", "Design and supplier quotes defined for manufacturing."))],
             tags=["Autodesk Inventor", _("Transmissão por polias", "Pulley drive"), _("Ciência dos materiais", "Materials science")]),
        dict(id="dosador", cats="academico", icone="pill", status="prototipo", meta=_("Técnico em Mecatrônica · SENAI · 2018", "Mechatronics Technician · SENAI · 2018"),
             titulo=_("Dosador automático de remédios", "Automatic medication dispenser"),
             linhas=[(DES, _("Ajudar pessoas, principalmente idosas, a tomar os medicamentos nos horários certos.", "Help people, especially the elderly, take their medication at the right times.")),
                     (EQ, _("Em parceria com o curso de Eletroeletrônica, projetamos um dispositivo programável: um motor posiciona o compartimento, outro libera o remédio na gaveta, e um buzzer e um LED avisam.", "In partnership with the Electronics course, we designed a programmable device: one motor positions the compartment, another releases the medication into a drawer, and a buzzer and LED give the alert.")),
                     (MC, _("Fiz a modelagem 3D, o detalhamento e a montagem das peças no Autodesk Inventor.", "I did the 3D modeling, detailing and assembly of the parts in Autodesk Inventor.")),
                     (RES, _("Protótipo que integrou mecânica, eletrônica e programação.", "A prototype that integrated mechanics, electronics and programming."))],
             tags=["Autodesk Inventor", _("Mecatrônica", "Mechatronics"), _("Automação", "Automation")]),
        dict(id="miller", cats="pessoal software", icone="languages", status="pessoal", meta=_("Aplicativo pessoal · Idiomas", "Personal app · Languages"),
             titulo="Miller Minute",
             linhas=[(_("O que é", "What it is"), _("Aplicativo para aprender idiomas em poucos minutos por dia, com foco em conversação. Combina repetição espaçada com exercícios de escuta, fala e escrita, histórias e situações reais.", "An app for learning languages in a few minutes a day, focused on conversation. It combines spaced repetition with listening, speaking and writing exercises, stories and real-life situations.")),
                     (_("Estado", "Status"), _("Começou pelo inglês e hoje inclui francês e italiano. Tem 303 testes automatizados.", "It started with English and now includes French and Italian. It has 303 automated tests."))],
             tags=["React", "TypeScript", "PWA", _("Repetição espaçada", "Spaced repetition")]),
        dict(id="alimentar", cats="pessoal software", icone="utensils", status="pessoal", meta=_("Aplicativo pessoal · Saúde", "Personal app · Health"),
             titulo=_("Controle alimentar", "Nutrition tracker"),
             linhas=[(_("O que é", "What it is"), _("Aplicativo que calcula metas pelo perfil, objetivo e treino do dia, mostra o que está abaixo ou acima do ideal e sugere alimentos para fechar a conta. Também planeja a semana e monta a lista de compras.", "An app that calculates targets from profile, goal and the day's training, shows what is below or above the ideal range and suggests foods to close the gap. It also plans the week and builds the shopping list.")),
                     (_("Estado", "Status"), _("Funciona sem internet, com os dados guardados só no aparelho. Tem 63 testes automatizados.", "It works offline, with data kept only on the device. It has 63 automated tests."))],
             tags=["JavaScript", "PWA", _("Análise de dados", "Data analysis")]),
        dict(id="sirene", cats="pessoal software", icone="music", status="dev", meta=_("Aplicativo pessoal · Música", "Personal app · Music"),
             titulo="Sirène",
             linhas=[(_("O que é", "What it is"), _("Espaço para estudar música: afinador pelo microfone, aulas de teoria e percepção, exercícios de voz e prática com teclado MIDI ou na tela.", "A space for studying music: a microphone tuner, theory and ear-training lessons, voice exercises and practice on a MIDI keyboard or on screen.")),
                     (_("Estado", "Status"), _("Em desenvolvimento, com 94 testes automatizados.", "In development, with 94 automated tests."))],
             tags=["React", "TypeScript", "Web Audio", "MIDI"]),
    ]

    # Uma linha por projeto no índice
    d["resumo_indice"] = {
        "meridian": _("Planejamento operacional com Excel e SAP", "Operational planning with Excel and SAP"), "calendario": _("Revisões distribuídas em 52 semanas", "Overhauls spread over 52 weeks"),
        "irm": _("Intervenções rápidas preparadas antes da parada", "Rapid interventions prepared before the stoppage"), "oficina": _("Espaço, ferramentas e documentação renovados", "Renewed space, tools and documentation"),
        "estoque": _("Quantidades ajustadas ao consumo", "Quantities matched to consumption"), "transporte": _("Contrato, fornecedor e rotas", "Contract, supplier and routes"),
        "apontamentos": _("Dados de produção confiáveis no SAP", "Reliable production data in SAP"), "dashboards": _("Power BI, Power Query e VBA", "Power BI, Power Query and VBA"),
        "torno": _("Python e C++ movendo uma máquina real", "Python and C++ moving a real machine"), "fadiga": _("Máquina dimensionada e modelada em 3D", "Machine sized and modeled in 3D"),
        "abrasometro": _("Ensaio de desgaste com custo acessível", "Affordable wear testing"), "dosador": _("Remédio na hora certa, com aviso", "Medication on time, with an alert"),
        "miller": _("Idiomas em poucos minutos por dia", "Languages in a few minutes a day"), "alimentar": _("Metas e nutrientes do dia", "Daily targets and nutrients"), "sirene": _("Um espaço para estudar música", "A space for studying music"),
    }

    # -------------------------------------------------------------- competências
    CONS, APL = _("Experiência consolidada", "Consolidated experience"), _("Aplicado em projetos", "Applied in projects")
    d["competencias"] = [
        ("wrench", _("Engenharia", "Engineering"), [
            (CONS, [_("Planejamento e Controle de Manutenção", "Maintenance planning and control"), _("Preventivas, corretivas e emergências", "Preventive, corrective and emergency work"), _("Indicadores: MTBF, MTTR, backlog", "KPIs: MTBF, MTTR, backlog"), "Autodesk Inventor"]),
            (APL, [_("Dimensionamento de máquinas", "Machine sizing"), _("Metrologia 1D, 2D e 3D", "1D, 2D and 3D metrology"), "AutoCAD", "FluidSim", "Proteus"])]),
        ("sliders", _("Gestão", "Management"), [
            (CONS, [_("Programação de equipes e recursos", "Team and resource scheduling"), _("Estoques MRO e sobressalentes", "MRO and spare parts inventory"), _("Contratos, fornecedores e terceirizados", "Contracts, suppliers and outsourced teams"), _("Propostas técnico-comerciais", "Technical and commercial proposals")]),
            (APL, [_("Melhoria de processos", "Process improvement"), _("Documentação técnica", "Technical documentation"), "Microsoft Project"])]),
        ("cpu", _("Tecnologia", "Technology"), [
            (CONS, ["SAP ERP", _("Excel avançado: VBA, macros e Power Query", "Advanced Excel: VBA, macros and Power Query")]),
            (APL, ["Power BI", "Python", _("PyQt5 e PyQt6", "PyQt5 and PyQt6"), "SAP GUI Scripting", _("C++ para Arduino", "C++ for Arduino"), "JavaScript", "Playwright", _("Git e GitHub", "Git and GitHub")])]),
    ]
    d["trabalho"] = [
        ("bulb", _("Iniciativa", "Initiative"), _("Idealizei o Meridian a partir das dificuldades que vi no planejamento de serviços e obtive o aval da liderança para continuar.", "I conceived Meridian from the difficulties I saw in service planning and got management's approval to continue."), "meridian"),
        ("search", _("Pensamento analítico", "Analytical thinking"), _("Revisei o estoque de sobressalentes comparando quantidades e consumo, e ajustei excessos, faltas e itens ausentes.", "I reviewed the spare parts inventory by comparing quantities and consumption, and adjusted excesses, shortages and missing items."), "estoque"),
        ("book", _("Aprendizado contínuo", "Continuous learning"), _("Comecei a programar por conta própria na pandemia. Em 2022, já usava Python para comandar um torno CNC.", "I started programming on my own during the pandemic. By 2022, I was using Python to control a CNC lathe."), "torno"),
        ("users", _("Colaboração", "Collaboration"), _("Desenvolvi o projeto da oficina de precisão junto com um mecânico, os fornecedores e a equipe de manutenção.", "I developed the precision workshop project together with a mechanic, suppliers and the maintenance team."), "oficina"),
        ("target", _("Visão sistêmica", "Systems thinking"), _("No calendário de 2027, conciliei prazos dos equipamentos, carga das equipes e conveniência dos clientes.", "In the 2027 calendar, I balanced equipment deadlines, team workload and customer convenience."), "calendario"),
        ("cable", _("Desenvolver soluções", "Building solutions"), _("Quando o software em Python e o Arduino precisavam se entender, escrevi eu mesmo a comunicação entre os dois.", "When the Python software and the Arduino needed to understand each other, I wrote the communication between them myself."), "torno"),
    ]

    # ------------------------------------------------------ estudos independentes
    d["estudos_intro"] = _("Comecei a estudar programação sozinho durante a pandemia. Desde então, aprendo construindo: cada assunto novo vira uma ferramenta que uso no trabalho ou em casa.",
                           "I started studying programming on my own during the pandemic. Since then I have learned by building: each new subject becomes a tool I use at work or at home.")
    d["estudos"] = [
        ("code", _("Desenvolvimento de software", "Software development"), _("Python, interfaces desktop, Git e testes automatizados em projetos próprios.", "Python, desktop interfaces, Git and automated tests in my own projects."), _("Arquitetura de software, integração por APIs, Java e Selenium.", "Software architecture, API integration, Java and Selenium.")),
        ("sparkles", _("Inteligência artificial aplicada à engenharia", "Artificial intelligence applied to engineering"), _("IA generativa como ferramenta de estudo e de desenvolvimento.", "Generative AI as a study and development tool."), _("Usos confiáveis em manutenção e planejamento, sempre com conferência humana.", "Reliable uses in maintenance and planning, always with human review.")),
        ("zap", _("Automação de processos", "Process automation"), _("VBA, Power Query e scripts no SAP.", "VBA, Power Query and SAP scripts."), _("Automações supervisionadas mais completas e DAX avançado no Power BI.", "More complete supervised automations and advanced DAX in Power BI.")),
        ("monitor", _("Produtos digitais", "Digital products"), _("Três aplicativos pessoais criados para resolver necessidades minhas.", "Three personal apps created to meet my own needs."), _("Desenho de interfaces e segurança de aplicações.", "Interface design and application security.")),
        ("globe", _("Idiomas", "Languages"), _("Inglês: leitura técnica intermediária.", "English: intermediate technical reading."), _("Inglês: conversação, hoje no nível básico. Também estudo francês e italiano.", "English: conversation, currently at a basic level. I am also studying French and Italian.")),
    ]

    # ------------------------------------------------------- formação, voluntariado
    d["formacao"] = [("grad", _("Engenharia Mecânica", "Mechanical Engineering"), _("Bacharelado · UNIP", "Bachelor's degree · UNIP"), "2018 – 2023"),
                     ("cpu", _("Técnico em Mecatrônica", "Mechatronics Technician"), "SENAI Roberto Simonsen", "2017 – 2018"),
                     ("wrench", _("Mecânico de Usinagem", "Machining Mechanic"), "SENAI Roberto Simonsen", "2015 – 2016")]
    d["voluntariado_intro"] = _("Na Gerdau, participei de ações voluntárias com a comunidade.", "At Gerdau, I took part in volunteer activities with the community.")
    d["voluntariado"] = [("heart", _("Educação infantil", "Early childhood education"), _("Pintura de uma escola de educação infantil.", "Painting an early childhood school.")),
                         ("users", _("Mercado de trabalho", "Job market"), _("Apresentações sobre o mercado de trabalho.", "Talks about the job market.")),
                         ("package", _("Campanhas de doces", "Candy drives"), _("Arrecadação para o Dia das Crianças e o Natal.", "Collections for Children's Day and Christmas."))]

    # ---------------------------------------------------------- além da engenharia
    d["alem_intro"] = _("O que ocupa minha cabeça quando não estou planejando manutenção.", "What fills my mind when I am not planning maintenance.")
    d["alem"] = [
        ("livros", _("Literatura e escrita criativa", "Literature and creative writing"), _("Gosto de ficção científica, distopias, filosofia e psicologia, e de imaginar universos com regras próprias.", "I enjoy science fiction, dystopias, philosophy and psychology, and imagining universes with their own rules.")),
        ("musica", _("Música", "Music"), _("Estou aprendendo teclado e violão e tenho interesse por composição.", "I am learning keyboard and guitar and am interested in composing.")),
        ("esportes", _("Esportes", "Sports"), _("Treino musculação e me interesso por artes marciais, principalmente Muay Thai e Kickboxing.", "I do weight training and am interested in martial arts, especially Muay Thai and kickboxing.")),
        ("idiomas", _("Idiomas e culturas", "Languages and cultures"), _("Estudo inglês, francês e italiano. Cada língua mostra um jeito diferente de ver as coisas.", "I study English, French and Italian. Each language shows a different way of seeing things.")),
        ("tecnologia", _("Tecnologia e experimentação", "Technology and experimentation"), _("Crio aplicativos para o meu dia a dia e testo novidades, incluindo inteligência artificial.", "I build apps for my daily life and try out new things, including artificial intelligence.")),
        ("jogos", _("Jogos e narrativas interativas", "Games and interactive stories"), _("Prefiro jogos com universos complexos, boas histórias e mistérios para investigar.", "I prefer games with complex universes, good stories and mysteries to investigate.")),
    ]
    d["contato"] = _("Estou aberto a oportunidades em manutenção, confiabilidade, processos e transformação digital.", "I am open to opportunities in maintenance, reliability, processes and digital transformation.")
    return d
