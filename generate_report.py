"""
Script gerador do relatório técnico do projeto Local Chat IA.
Gera H:/PYTHON/Chat Ia Local/relatorio_tecnico.pdf
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from datetime import datetime

OUTPUT = "relatorio_tecnico.pdf"

# ── Estilos ────────────────────────────────────────────────────────────────

def build_styles():
    base = getSampleStyleSheet()

    styles = {
        "title": ParagraphStyle(
            "ReportTitle",
            parent=base["Title"],
            fontSize=22,
            leading=28,
            spaceAfter=6,
            textColor=colors.HexColor("#1a237e"),
            alignment=TA_CENTER,
        ),
        "subtitle": ParagraphStyle(
            "ReportSubtitle",
            parent=base["Normal"],
            fontSize=11,
            leading=14,
            spaceAfter=4,
            textColor=colors.HexColor("#455a64"),
            alignment=TA_CENTER,
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontSize=14,
            leading=18,
            spaceBefore=18,
            spaceAfter=6,
            textColor=colors.HexColor("#1565c0"),
            borderPad=4,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontSize=12,
            leading=16,
            spaceBefore=12,
            spaceAfter=4,
            textColor=colors.HexColor("#1976d2"),
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base["Heading3"],
            fontSize=10,
            leading=14,
            spaceBefore=8,
            spaceAfter=3,
            textColor=colors.HexColor("#0288d1"),
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["Normal"],
            fontSize=9,
            leading=13,
            spaceAfter=4,
            alignment=TA_JUSTIFY,
        ),
        "body_left": ParagraphStyle(
            "BodyLeft",
            parent=base["Normal"],
            fontSize=9,
            leading=13,
            spaceAfter=4,
            alignment=TA_LEFT,
        ),
        "code": ParagraphStyle(
            "Code",
            parent=base["Code"],
            fontSize=8,
            leading=11,
            spaceAfter=4,
            fontName="Courier",
            backColor=colors.HexColor("#f5f5f5"),
            leftIndent=12,
            rightIndent=12,
            borderPad=6,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["Normal"],
            fontSize=9,
            leading=13,
            leftIndent=16,
            bulletIndent=6,
            spaceAfter=2,
        ),
        "table_header": ParagraphStyle(
            "TableHeader",
            parent=base["Normal"],
            fontSize=9,
            leading=12,
            fontName="Helvetica-Bold",
            textColor=colors.white,
            alignment=TA_CENTER,
        ),
        "table_cell": ParagraphStyle(
            "TableCell",
            parent=base["Normal"],
            fontSize=8,
            leading=11,
            alignment=TA_LEFT,
        ),
        "meta": ParagraphStyle(
            "Meta",
            parent=base["Normal"],
            fontSize=8,
            leading=11,
            textColor=colors.HexColor("#607d8b"),
            alignment=TA_CENTER,
        ),
        "badge": ParagraphStyle(
            "Badge",
            parent=base["Normal"],
            fontSize=8,
            leading=11,
            textColor=colors.HexColor("#2e7d32"),
            fontName="Helvetica-Bold",
        ),
    }
    return styles


# ── Helpers ────────────────────────────────────────────────────────────────

def hr(story, color="#1565c0", thickness=1):
    story.append(HRFlowable(width="100%", thickness=thickness,
                             color=colors.HexColor(color), spaceAfter=4))

def section(story, text, styles):
    story.append(Spacer(1, 4))
    story.append(Paragraph(text, styles["h1"]))
    hr(story, "#1565c0", 0.5)

def subsection(story, text, styles):
    story.append(Paragraph(text, styles["h2"]))

def subsubsection(story, text, styles):
    story.append(Paragraph(text, styles["h3"]))

def body(story, text, styles):
    story.append(Paragraph(text, styles["body"]))

def code_block(story, text, styles):
    story.append(Paragraph(text.replace("\n", "<br/>").replace(" ", "&nbsp;"),
                            styles["code"]))

def bullet_list(story, items, styles):
    for item in items:
        story.append(Paragraph(f"&bull; {item}", styles["bullet"]))

def make_table(headers, rows, col_widths=None):
    s = styles_cache
    header_row = [Paragraph(h, s["table_header"]) for h in headers]
    data = [header_row]
    for row in rows:
        data.append([Paragraph(str(c), s["table_cell"]) for c in row])

    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1565c0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.HexColor("#f8f9fa"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cfd8dc")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


styles_cache = {}


# ── Conteúdo das seções ────────────────────────────────────────────────────

def build_cover(story, styles):
    story.append(Spacer(1, 2 * cm))
    story.append(Paragraph("LOCAL CHAT IA", styles["title"]))
    story.append(Paragraph("Relatório Técnico de Especificações", styles["subtitle"]))
    story.append(Spacer(1, 0.4 * cm))
    hr(story, "#1565c0", 2)
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph(
        f"Versão 1.1.0 &nbsp;|&nbsp; Gerado em {datetime.now().strftime('%d/%m/%Y %H:%M')} "
        f"&nbsp;|&nbsp; Plataforma: Windows 11 Pro",
        styles["meta"]
    ))
    story.append(Spacer(1, 0.6 * cm))

    # Caixa de resumo executivo
    summary_data = [
        [Paragraph("<b>Campo</b>", styles["table_header"]),
         Paragraph("<b>Valor</b>", styles["table_header"])],
        [Paragraph("Finalidade", styles["table_cell"]),
         Paragraph("Interface desktop para chat com LLMs locais via Ollama", styles["table_cell"])],
        [Paragraph("Linguagem", styles["table_cell"]),
         Paragraph("Python 3.10+", styles["table_cell"])],
        [Paragraph("Framework UI", styles["table_cell"]),
         Paragraph("CustomTkinter 5.2.2", styles["table_cell"])],
        [Paragraph("Backend LLM", styles["table_cell"]),
         Paragraph("Ollama (HTTP REST local, porta 11434)", styles["table_cell"])],
        [Paragraph("Modelo padrao", styles["table_cell"]),
         Paragraph("qwen2.5:latest (configuravel)", styles["table_cell"])],
        [Paragraph("Persistencia", styles["table_cell"]),
         Paragraph("SQLite — sessoes/mensagens e cache semantico", styles["table_cell"])],
        [Paragraph("Cache semantico", styles["table_cell"]),
         Paragraph("SentenceTransformer all-MiniLM-L6-v2, cosine >= 0.85", styles["table_cell"])],
        [Paragraph("Voz", styles["table_cell"]),
         Paragraph("Whisper Tiny (openai/whisper-tiny), GPU/CPU auto", styles["table_cell"])],
        [Paragraph("GPU", styles["table_cell"]),
         Paragraph("NVIDIA CUDA 11.8 (PyNVML para monitoramento)", styles["table_cell"])],
        [Paragraph("Repositorio", styles["table_cell"]),
         Paragraph("github.com/JFWOH/Chat_Ia_Local", styles["table_cell"])],
    ]
    t = Table(summary_data, colWidths=[4.5 * cm, 12.5 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1565c0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.HexColor("#e8eaf6"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9fa8da")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(t)
    story.append(PageBreak())


def build_toc(story, styles):
    section(story, "Sumario", styles)
    toc_items = [
        ("1", "Visao Geral do Projeto", "3"),
        ("2", "Arquitetura do Sistema", "4"),
        ("3", "Modulos Backend", "5"),
        ("   3.1", "OllamaClient", "5"),
        ("   3.2", "SemanticCache", "6"),
        ("   3.3", "SessionManager", "7"),
        ("   3.4", "ModelManager", "8"),
        ("   3.5", "VoiceHandler", "9"),
        ("4", "Interface Grafica (GUI)", "10"),
        ("   4.1", "ChatWindow", "10"),
        ("   4.2", "Config / Logger / Styles", "11"),
        ("5", "Modulo Principal (app.py)", "12"),
        ("6", "Catalogo de Modelos LLM", "13"),
        ("7", "Esquema de Banco de Dados", "14"),
        ("8", "Stack Tecnologica", "15"),
        ("9", "Fluxo de Geracao de Resposta", "16"),
        ("10", "Historico de Bugs Criticos e Correcoes", "17"),
        ("11", "Configuracao (config.json)", "19"),
        ("12", "Roadmap e Proximas Fases", "20"),
        ("13", "Instrucoes de Instalacao", "21"),
    ]
    toc_data = [[
        Paragraph("<b>Sec.</b>", styles["table_header"]),
        Paragraph("<b>Titulo</b>", styles["table_header"]),
        Paragraph("<b>Pag.</b>", styles["table_header"]),
    ]]
    for num, title, page in toc_items:
        toc_data.append([
            Paragraph(num, styles["table_cell"]),
            Paragraph(title, styles["table_cell"]),
            Paragraph(page, styles["table_cell"]),
        ])
    t = Table(toc_data, colWidths=[2 * cm, 13.5 * cm, 1.5 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1565c0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.HexColor("#f8f9fa"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cfd8dc")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(t)
    story.append(PageBreak())


def build_overview(story, styles):
    section(story, "1. Visao Geral do Projeto", styles)
    body(story,
         "Local Chat IA e uma aplicacao desktop de chat inteligente que executa modelos de linguagem (LLMs) "
         "inteiramente de forma local, sem dependencia de nuvem ou conexao externa. O sistema integra uma "
         "interface grafica moderna com um backend modular composto por cache semantico, gestao de sessoes, "
         "reconhecimento de voz e monitoramento de GPU.", styles)
    body(story,
         "A aplicacao foi projetada para hardware consumer com GPU NVIDIA (VRAM minima 2 GB), permitindo "
         "privacidade total das conversas, baixa latencia e operacao offline continua.", styles)

    subsection(story, "Objetivos Principais", styles)
    bullet_list(story, [
        "Executar LLMs localmente via Ollama sem dependencia de APIs externas",
        "Manter historico multi-turno de conversas com persistencia em SQLite",
        "Acelerar respostas repetidas com cache semantico por similaridade cosseno",
        "Oferecer entrada de voz via Whisper Tiny (CPU/GPU)",
        "Permitir troca de modelos em tempo de execucao com auto-selecao por VRAM",
        "Exportar conversas em PDF com formatacao profissional",
        "Gerenciar multiplas sessoes de conversa independentes",
    ], styles)

    subsection(story, "Restricoes e Requisitos de Sistema", styles)
    reqs = [
        ["Componente", "Requisito Minimo", "Recomendado"],
        ["Sistema Operacional", "Windows 10 64-bit", "Windows 11 Pro"],
        ["Python", "3.10", "3.11+"],
        ["RAM", "8 GB", "16 GB"],
        ["GPU VRAM", "2 GB NVIDIA CUDA", "6+ GB (para qwen2.5)"],
        ["CUDA", "11.8", "12.x"],
        ["Espaco em disco", "5 GB (modelos)", "20+ GB"],
        ["Ollama", "v0.1.x+", "ultima versao"],
    ]
    story.append(make_table(reqs[0], reqs[1:],
                            col_widths=[5 * cm, 5.5 * cm, 6.5 * cm]))


def build_architecture(story, styles):
    section(story, "2. Arquitetura do Sistema", styles)
    body(story,
         "A arquitetura segue o padrao MVC adaptado com camadas bem definidas. "
         "O controlador central (ChatApplication em app.py) coordena todos os modulos, "
         "enquanto a GUI e completamente desacoplada do backend via callbacks.", styles)

    subsection(story, "Diagrama de Componentes (representacao textual)", styles)
    arch = (
        "┌─────────────────────────────────────────────────────────┐\n"
        "│                    app.py (Controller)                   │\n"
        "│  ChatApplication                                         │\n"
        "│  ├── ChatWindow (GUI)          ──── CustomTkinter        │\n"
        "│  ├── OllamaClient (Backend)    ──── requests + streaming │\n"
        "│  ├── SemanticCache (Backend)   ──── SQLite + embeddings  │\n"
        "│  ├── SessionManager (Backend)  ──── SQLite               │\n"
        "│  ├── ModelManager (Backend)    ──── Ollama /api/tags     │\n"
        "│  ├── VoiceHandler (Backend)    ──── Whisper Tiny         │\n"
        "│  ├── Config (Utils)            ──── config.json          │\n"
        "│  └── RateLimiter (inline)      ──── threading.Lock       │\n"
        "└─────────────────────────────────────────────────────────┘\n"
        "         │                          │\n"
        "  ┌──────▼──────┐           ┌───────▼──────┐\n"
        "  │ Ollama API  │           │ SQLite DBs   │\n"
        "  │ :11434      │           │ sessions.db  │\n"
        "  │ /api/generate│          │ chat_cache.db│\n"
        "  └─────────────┘           └──────────────┘"
    )
    story.append(Paragraph(
        arch.replace("\n", "<br/>").replace(" ", "&nbsp;").replace("─", "-").replace("│", "|").replace("├", "+").replace("└", "+").replace("┌", "+").replace("┐", "+").replace("┘", "+").replace("┤", "+").replace("┬", "+").replace("┼", "+").replace("▼", "v"),
        styles["code"]
    ))

    subsection(story, "Fluxo de Dados Principal", styles)
    bullet_list(story, [
        "Usuario digita mensagem na ChatWindow",
        "ChatWindow dispara _generate_in_thread() em daemon thread",
        "SemanticCache.get() verifica similaridade cosseno (threshold 0.85)",
        "Cache HIT: resposta retornada diretamente (sem LLM)",
        "Cache MISS: OllamaClient.generate() faz streaming POST /api/generate",
        "Chunks chegam via iter_lines() e sao enviados a UI via root.after(0, fn)",
        "Resposta completa salva no SemanticCache e SessionManager",
        "RateLimiter verifica limite de 10 req/60s antes de cada geracao",
    ], styles)


def build_backend(story, styles):
    section(story, "3. Modulos Backend", styles)

    # OllamaClient
    subsection(story, "3.1 OllamaClient (backend/ollama_client.py)", styles)
    body(story,
         "Cliente HTTP sincrono para a API Ollama. Substituiu implementacao async/aiohttp "
         "para resolver incompatibilidade fundamental entre asyncio e Tkinter no Windows. "
         "Toda geracao ocorre em thread de background via requests.post com stream=True.", styles)

    methods = [
        ["Metodo", "Assinatura", "Descricao"],
        ["__init__", "(model_name: str)", "Inicializa cliente, configura GPU via PyNVML"],
        ["generate", "(prompt: str) -> Generator", "Gera resposta em streaming. Constroi prompt com historico. Yields chunks de texto."],
        ["_build_prompt", "(user_message: str) -> str", "Monta prompt concatenando system_prompt + historico multi-turno + mensagem atual"],
        ["add_to_history", "(role, content)", "Adiciona turno ao historico em memoria"],
        ["clear_history", "()", "Limpa historico (chamado ao trocar modelo ou iniciar nova conversa)"],
        ["set_model", "(model_name: str)", "Troca modelo e limpa historico automaticamente"],
        ["check_gpu_memory", "() -> bool", "Retorna True se GPU tem mais de 2 GB livres"],
        ["get_gpu_vram_free_gb", "() -> float", "Retorna VRAM livre em GB via pynvml"],
        ["set_system_prompt", "(prompt: Optional[str])", "Define prompt de sistema para contexto persistente"],
        ["load_history", "(history: List[Dict])", "Carrega historico externo (sessao anterior)"],
        ["close", "()", "No-op — compatibilidade de interface"],
    ]
    story.append(make_table(methods[0], methods[1:],
                            col_widths=[3.5 * cm, 5 * cm, 8.5 * cm]))

    story.append(Spacer(1, 6))
    subsubsection(story, "Parametros de Inferencia (enviados em options)", styles)
    params = [
        ["Parametro", "Valor Padrao", "Descricao"],
        ["temperature", "0.7", "Criatividade da geracao (0.1-1.0)"],
        ["num_predict", "2048", "Maximo de tokens gerados por resposta"],
        ["repeat_penalty", "1.1", "Penalidade para repeticoes"],
        ["top_k", "40", "Considera apenas top-K tokens na amostragem"],
        ["top_p", "0.9", "Nucleus sampling — acumula ate 90% de probabilidade"],
    ]
    story.append(make_table(params[0], params[1:],
                            col_widths=[4 * cm, 3.5 * cm, 9.5 * cm]))

    # SemanticCache
    story.append(PageBreak())
    subsection(story, "3.2 SemanticCache (backend/semantic_cache.py)", styles)
    body(story,
         "Cache semantico baseado em embeddings vetoriais. Evita chamadas redundantes ao LLM "
         "para perguntas semanticamente identicas, reduzindo latencia de segundos para milissegundos "
         "em respostas cacheadas.", styles)

    cache_methods = [
        ["Metodo", "Descricao"],
        ["get_embedding(text)", "Gera embedding 384-dim via SentenceTransformer (lazy load na primeira chamada)"],
        ["cosine_similarity(a, b)", "Calcula similaridade cosseno entre dois vetores numpy"],
        ["get(prompt)", "Busca resposta no cache. Retorna str se similarity >= 0.85, None caso contrario"],
        ["add(prompt, response, embedding)", "Insere par prompt/resposta. Aceita embedding pre-computado para evitar reprocessamento"],
        ["clear()", "Remove todas as entradas do banco de dados SQLite"],
    ]
    story.append(make_table(cache_methods[0], cache_methods[1:],
                            col_widths=[6 * cm, 11 * cm]))

    story.append(Spacer(1, 4))
    body(story,
         "<b>Modelo de embedding:</b> sentence-transformers/all-MiniLM-L6-v2 — gera vetores de 384 dimensoes, "
         "leve e eficiente para CPU. Carregado com lazy loading na primeira consulta para nao atrasar "
         "a inicializacao da aplicacao.", styles)
    body(story,
         "<b>Guard anti-envenenamento:</b> respostas de erro (prefixadas com ⚠) NAO sao cacheadas, "
         "evitando que mensagens de falha sejam retornadas como cache hits.", styles)

    # SessionManager
    subsection(story, "3.3 SessionManager (backend/session_manager.py)", styles)
    body(story,
         "Gerencia persistencia de conversas em SQLite (data/sessions.db). Cada sessao e identificada "
         "por UUID e contem titulo auto-gerado a partir da primeira mensagem do usuario.", styles)

    sm_methods = [
        ["Metodo", "Descricao"],
        ["new_session(model, title)", "Cria nova sessao com UUID, registra no banco, ativa como corrente"],
        ["activate_session(session_id)", "Ativa sessao existente como corrente"],
        ["list_sessions(limit=50)", "Retorna sessoes mais recentes (ORDER BY updated_at DESC)"],
        ["delete_session(session_id)", "Remove sessao e mensagens (CASCADE)"],
        ["rename_session(session_id, title)", "Renomeia sessao"],
        ["update_session_model(session_id, model)", "Atualiza modelo associado a sessao"],
        ["auto_title(session_id)", "Gera titulo automatico dos primeiros 50 chars da primeira mensagem"],
        ["add_message(role, content)", "Insere mensagem na sessao ativa; atualiza updated_at"],
        ["get_messages(session_id)", "Retorna todas as mensagens em ordem cronologica"],
        ["get_history_for_llm(session_id)", "Retorna historico no formato [{role, content}] sem mensagens system"],
        ["clear_messages(session_id)", "Remove mensagens mantendo a sessao"],
    ]
    story.append(make_table(sm_methods[0], sm_methods[1:],
                            col_widths=[6.5 * cm, 10.5 * cm]))

    # ModelManager
    story.append(PageBreak())
    subsection(story, "3.4 ModelManager (backend/model_manager.py)", styles)
    body(story,
         "Cataloga perfis de modelos conhecidos e consulta a API Ollama para descoberta de modelos "
         "instalados localmente. Fornece metadados para a UI (VRAM, contexto, capacidades).", styles)

    mm_methods = [
        ["Metodo", "Descricao"],
        ["fetch_installed_models()", "GET /api/tags — retorna lista de nomes instalados (sincrono, chamar em background thread)"],
        ["get_installed()", "Retorna lista cacheada em memoria"],
        ["get_profile(model_name)", "Retorna ModelProfile ou None para modelos desconhecidos"],
        ["get_display_name(model_name)", "Nome legivel para UI; fallback para nome bruto"],
        ["recommend_model(vram_free_gb)", "Recomenda melhor modelo que cabe na VRAM disponivel"],
        ["models_for_task(task)", "Filtra modelos por capacidade ('chat','code','reasoning','math','multilingual')"],
        ["build_dropdown_options()", "Lista ordenada: modelos com perfil conhecido primeiro"],
        ["profile_summary(model_name)", "String de resumo para tooltip: VRAM, contexto, capacidades"],
    ]
    story.append(make_table(mm_methods[0], mm_methods[1:],
                            col_widths=[6 * cm, 11 * cm]))

    # VoiceHandler
    subsection(story, "3.5 VoiceHandler (backend/voice_handler.py)", styles)
    body(story,
         "Transcricao de audio para texto usando Whisper Tiny da OpenAI. "
         "O modelo e carregado na inicializacao e movido automaticamente para GPU se disponivel.", styles)

    vh = [
        ["Metodo", "Descricao"],
        ["setup_whisper()", "Carrega WhisperProcessor e WhisperForConditionalGeneration; move para CUDA se disponivel"],
        ["transcribe(audio_data: np.ndarray)", "Normaliza audio, processa com taxa 16000 Hz, retorna transcricao em texto"],
    ]
    story.append(make_table(vh[0], vh[1:], col_widths=[5.5 * cm, 11.5 * cm]))
    body(story,
         "<b>Modelo:</b> openai/whisper-tiny | <b>Input:</b> numpy float32, mono, 16000 Hz | "
         "<b>Output:</b> str (texto transcrito)", styles)


def build_gui(story, styles):
    section(story, "4. Interface Grafica (GUI)", styles)

    subsection(story, "4.1 ChatWindow (gui/chat_window.py)", styles)
    body(story,
         "Componente principal da interface. Herda de ctk.CTkFrame e contem todos os widgets "
         "de interacao com o usuario. Toda atualizacao de widget e agendada via root.after(0, fn) "
         "para garantir thread safety.", styles)

    cw_attrs = [
        ["Atributo / Widget", "Tipo", "Descricao"],
        ["chat_display", "ScrolledText", "Area de exibicao do chat (state=disabled, editavel apenas por codigo)"],
        ["user_input", "CTkEntry", "Campo de entrada de texto do usuario"],
        ["send_button", "CTkButton", "Envia mensagem (ativa Enter tambem)"],
        ["model_dropdown", "CTkComboBox", "Selecao de modelo LLM instalado"],
        ["clear_button", "CTkButton", "Limpa chat e inicia nova conversa"],
        ["voice_button", "CTkButton", "Inicia/para gravacao de voz"],
        ["export_button", "CTkButton", "Exporta conversa para PDF"],
        ["placeholder_active", "bool", "Controla visibilidade do placeholder no input"],
        ["stream", "sounddevice.InputStream", "Stream de audio para gravacao de voz"],
    ]
    story.append(make_table(cw_attrs[0], cw_attrs[1:],
                            col_widths=[4.5 * cm, 3.5 * cm, 9 * cm]))

    story.append(Spacer(1, 6))
    cw_methods = [
        ["Metodo", "Descricao"],
        ["send_message()", "Le input, valida, exibe na UI, dispara geracao em thread"],
        ["_generate_in_thread(message)", "Inicia daemon thread com _generate_thread"],
        ["_generate_thread(message)", "Thread de background: rate limit → cache → LLM → cache save → session save"],
        ["generate_response(message)", "Entry point publico chamado pelo controller"],
        ["_schedule_ui(fn)", "Agenda fn na thread principal via master.after(0, fn)"],
        ["add_message(role, content)", "Insere mensagem formatada no chat_display (toggle state)"],
        ["update_response(full_text)", "Atualiza ultimo bloco do assistant em tempo real durante streaming"],
        ["clear_chat()", "Limpa display e chama app.new_conversation() — SEM recursao circular"],
        ["update_model_dropdown(models)", "Atualiza lista de modelos no CTkComboBox"],
        ["toggle_recording()", "Inicia/para gravacao de voz com sounddevice"],
        ["_stop_recording()", "Para stream de audio"],
        ["_process_audio(audio_data)", "Transcricao via VoiceHandler e insercao no input"],
    ]
    story.append(make_table(cw_methods[0], cw_methods[1:],
                            col_widths=[5 * cm, 12 * cm]))

    subsection(story, "4.2 Modulos Auxiliares da GUI", styles)
    aux = [
        ["Arquivo", "Classe/Funcao", "Descricao"],
        ["utils/config.py", "Config", "Carrega/salva config.json; getters/setters para theme, model, temperature, cache, voice"],
        ["utils/logger.py", "setup_logger()", "Configura logging para arquivo e console; guard contra handlers duplicados"],
        ["gui/styles.py", "—", "Constantes de cor, fontes e dimensoes para consistencia visual"],
    ]
    story.append(make_table(aux[0], aux[1:], col_widths=[4 * cm, 4 * cm, 9 * cm]))


def build_app(story, styles):
    section(story, "5. Modulo Principal (app.py)", styles)
    body(story,
         "ChatApplication e o controlador central que instancia todos os modulos e coordena "
         "o ciclo de vida da aplicacao. RateLimiter e definido no mesmo arquivo.", styles)

    app_methods = [
        ["Metodo", "Descricao"],
        ["__init__()", "Instancia todos os modulos, configura tema, cria janela principal, agenda carga de modelos"],
        ["_setup_theme()", "Aplica tema (dark/light) via ctk.set_appearance_mode"],
        ["_load_installed_models()", "Consulta Ollama em background thread e atualiza dropdown"],
        ["run()", "Inicia mainloop do Tkinter"],
        ["_on_close()", "Encerra app de forma limpa (fecha ollama_client, destroi janela)"],
        ["change_model(model_name)", "Troca modelo no cliente, config e sessao ativa"],
        ["get_available_models()", "Retorna modelos instalados ou lista de fallback hardcoded"],
        ["new_conversation()", "Limpa historico LLM e cria nova sessao — NAO chama clear_chat (previne recursao circular)"],
        ["save_message(role, content)", "Persiste mensagem e dispara auto_title na primeira mensagem do usuario"],
        ["generate_response(message)", "Delega para chat_window.generate_response()"],
        ["export_chat_to_pdf()", "Abre dialogo de salvamento, exporta texto do chat para PDF via reportlab"],
    ]
    story.append(make_table(app_methods[0], app_methods[1:],
                            col_widths=[5.5 * cm, 11.5 * cm]))

    subsection(story, "RateLimiter (inline em app.py)", styles)
    body(story,
         "Limita requisicoes ao LLM a 10 por janela de 60 segundos. "
         "Thread-safe via threading.Lock. Usa lista com timestamps e limpeza por tempo.", styles)
    rl = [
        ["Parametro", "Valor"],
        ["max_requests", "10"],
        ["time_window", "60 segundos"],
        ["Algoritmo", "Sliding window com lista de timestamps"],
        ["Thread safety", "threading.Lock em check()"],
    ]
    story.append(make_table(rl[0], rl[1:], col_widths=[6 * cm, 11 * cm]))


def build_models(story, styles):
    section(story, "6. Catalogo de Modelos LLM Suportados", styles)
    body(story,
         "O ModelManager mantem um catalogo de perfis de modelos conhecidos. "
         "Modelos instalados que nao constam no catalogo aparecem no dropdown sem metadados de perfil.", styles)

    models_data = [
        ["Nome (Ollama)", "Display", "VRAM", "Contexto", "Temp.", "Capacidades", "MoE"],
        ["phi3-mini:latest", "Phi3 Mini", "2.0 GB", "4K", "0.7", "chat, reasoning", "Nao"],
        ["phi3:latest", "Phi3", "2.2 GB", "4K", "0.7", "chat, reasoning", "Nao"],
        ["qwen2.5:latest", "Qwen 2.5 7B", "5.0 GB", "32K", "0.7", "chat, code, reasoning, multilingual", "Nao"],
        ["qwen2.5:3b", "Qwen 2.5 3B", "2.5 GB", "32K", "0.7", "chat, multilingual", "Nao"],
        ["qwen3:latest", "Qwen 3", "5.0 GB", "32K", "0.6", "chat, code, reasoning, multilingual", "Nao"],
        ["qwen3:30b-a3b", "Qwen 3 MoE 30B-A3B", "4.0 GB", "32K", "0.6", "chat, code, reasoning, math, multilingual", "Sim 3B ativos"],
        ["deepseek-coder:6.7b-instruct-q4_K_M", "DeepSeek Coder 6.7B", "4.5 GB", "16K", "0.3", "code", "Nao"],
    ]
    story.append(make_table(
        models_data[0], models_data[1:],
        col_widths=[4.5 * cm, 3.2 * cm, 1.8 * cm, 1.8 * cm, 1.5 * cm, 4.5 * cm, 1.7 * cm]
    ))

    story.append(Spacer(1, 6))
    body(story,
         "<b>Destaque — Qwen 3 MoE 30B-A3B:</b> Modelo Mixture-of-Experts com 30B parametros totais "
         "e apenas 3B ativos por inferencia. Oferece qualidade proxima a modelos grandes com consumo "
         "de VRAM equivalente a modelos de 3B, tornando-o ideal para hardware com 4-6 GB de VRAM.", styles)
    body(story,
         "<b>DeepSeek Coder 6.7B q4_K_M:</b> Quantizado 4-bit K_M — reducao de tamanho em ~60% com "
         "degradacao minima de qualidade. Especialista em geracao e analise de codigo.", styles)


def build_schema(story, styles):
    section(story, "7. Esquema de Banco de Dados", styles)

    subsection(story, "7.1 data/sessions.db — Sessoes e Mensagens", styles)
    schema1 = [
        ["Tabela", "Coluna", "Tipo", "Restricao", "Descricao"],
        ["sessions", "id", "TEXT", "PRIMARY KEY", "UUID da sessao"],
        ["sessions", "title", "TEXT", "NOT NULL DEFAULT 'Nova conversa'", "Titulo auto-gerado ou manual"],
        ["sessions", "model", "TEXT", "NOT NULL DEFAULT ''", "Modelo LLM usado na sessao"],
        ["sessions", "created_at", "TEXT", "NOT NULL", "ISO 8601 timestamp de criacao"],
        ["sessions", "updated_at", "TEXT", "NOT NULL", "ISO 8601 timestamp de ultima atualizacao"],
        ["messages", "id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "ID sequencial da mensagem"],
        ["messages", "session_id", "TEXT", "FK sessions(id) ON DELETE CASCADE", "Sessao pai"],
        ["messages", "role", "TEXT", "NOT NULL", "'user', 'assistant' ou 'system'"],
        ["messages", "content", "TEXT", "NOT NULL", "Conteudo da mensagem"],
        ["messages", "created_at", "TEXT", "NOT NULL", "ISO 8601 timestamp"],
    ]
    story.append(make_table(schema1[0], schema1[1:],
                            col_widths=[2.5 * cm, 2.5 * cm, 2 * cm, 5 * cm, 5 * cm]))

    body(story, "<b>Indice:</b> idx_messages_session ON messages(session_id) — acesso rapido por sessao.", styles)
    body(story, "<b>PRAGMA:</b> foreign_keys = ON — garante integridade referencial.", styles)

    subsection(story, "7.2 cache/chat_cache.db — Cache Semantico", styles)
    schema2 = [
        ["Tabela", "Coluna", "Tipo", "Descricao"],
        ["cache", "id", "INTEGER PK AUTOINCREMENT", "ID sequencial"],
        ["cache", "prompt", "TEXT NOT NULL", "Texto original da pergunta"],
        ["cache", "response", "TEXT NOT NULL", "Resposta cacheada do LLM"],
        ["cache", "embedding", "BLOB NOT NULL", "Vetor float32 384-dim serializado (tobytes)"],
        ["cache", "created_at", "TIMESTAMP", "Timestamp de insercao (DEFAULT CURRENT_TIMESTAMP)"],
    ]
    story.append(make_table(schema2[0], schema2[1:],
                            col_widths=[2 * cm, 2.5 * cm, 4 * cm, 8.5 * cm]))


def build_stack(story, styles):
    section(story, "8. Stack Tecnologica", styles)

    stack = [
        ["Categoria", "Biblioteca / Ferramenta", "Versao", "Funcao"],
        ["GUI", "customtkinter", "5.2.2", "Framework UI moderno baseado em Tkinter"],
        ["HTTP", "requests", ">=2.28", "Cliente HTTP sincrono para Ollama API"],
        ["ML Embeddings", "sentence-transformers", "2.2.2", "Modelo all-MiniLM-L6-v2 para cache semantico"],
        ["ML Deep Learning", "torch (CUDA 11.8)", "2.2.0+cu118", "Runtime GPU para embeddings e Whisper"],
        ["ML Transformers", "transformers", "4.37.2", "Carregamento do modelo Whisper Tiny"],
        ["Numerica", "numpy", "1.24.3", "Operacoes vetoriais para embeddings"],
        ["GPU Monitor", "pynvml", "11.5.0", "Monitoramento de VRAM via NVML"],
        ["PDF Export", "reportlab", "4.0.7", "Geracao de PDFs para exportacao de chat"],
        ["Audio Input", "sounddevice", "0.4.6", "Captura de audio para reconhecimento de voz"],
        ["Audio I/O", "soundfile", "0.12.1", "Leitura/escrita de arquivos de audio"],
        ["HuggingFace", "huggingface-hub", "0.19.4", "Download de modelos (Whisper)"],
        ["Configuracao", "python-dotenv", "1.0.0", "Variaveis de ambiente"],
        ["Markdown", "markdown", "3.5.2", "Renderizacao de markdown no chat"],
        ["Banco de Dados", "sqlite3", "stdlib", "Persistencia de sessoes e cache"],
        ["LLM Server", "Ollama", ">=0.1.x", "Servidor local de modelos LLM"],
    ]
    story.append(make_table(stack[0], stack[1:],
                            col_widths=[3.5 * cm, 4.5 * cm, 3 * cm, 6 * cm]))


def build_flow(story, styles):
    section(story, "9. Fluxo Detalhado de Geracao de Resposta", styles)
    body(story,
         "O fluxo completo desde o input do usuario ate a exibicao da resposta, "
         "incluindo todos os pontos de decisao e chamadas entre modulos:", styles)

    steps = [
        ["Etapa", "Componente", "Acao"],
        ["1", "ChatWindow.send_message()", "Le texto do input; valida (nao vazio, nao placeholder); exibe mensagem do usuario no display"],
        ["2", "ChatWindow._generate_in_thread()", "Inicia daemon thread para nao bloquear UI"],
        ["3", "RateLimiter.check()", "Verifica se ultimas 10 requisicoes estao dentro da janela de 60s; bloqueia se excedido"],
        ["4", "SemanticCache.get(message)", "Gera embedding do prompt; busca no SQLite; compara cosine similarity com todos os registros"],
        ["4a", "CACHE HIT", "Retorna resposta cacheada; exibe na UI; FIM do fluxo"],
        ["4b", "CACHE MISS", "Continua para geracao LLM"],
        ["5", "SemanticCache.get_embedding()", "Pre-computa embedding do prompt para reutilizar no passo 8"],
        ["6", "OllamaClient.generate(prompt)", "Constroi prompt completo (system + historico + nova mensagem); envia POST /api/generate com stream=True"],
        ["7", "Streaming loop", "iter_lines() recebe chunks JSON; extrai campo 'response'; acumula full_response"],
        ["8", "UI update (root.after)", "Cada chunk agendado via _schedule_ui para exibicao em tempo real no display"],
        ["9", "SemanticCache.add()", "Armazena prompt + resposta + embedding pre-computado no banco"],
        ["10", "ChatApplication.save_message()", "Persiste mensagem do usuario e resposta no SessionManager (SQLite)"],
        ["11", "SessionManager.auto_title()", "Na primeira mensagem do usuario: gera titulo automatico da sessao"],
    ]
    story.append(make_table(steps[0], steps[1:],
                            col_widths=[1.5 * cm, 5 * cm, 10.5 * cm]))


def build_bugs(story, styles):
    section(story, "10. Historico de Bugs Criticos e Correcoes", styles)
    body(story,
         "Registro completo dos problemas encontrados durante o desenvolvimento e suas solucoes definitivas. "
         "Util para rastrear decisoes de arquitetura e evitar regressoes.", styles)

    bugs = [
        ["ID", "Severidade", "Componente", "Descricao do Bug", "Causa Raiz", "Solucao Implementada"],

        ["B-01", "CRITICO", "ollama_client.py",
         "Erro HTTP 500 em todas as requisicoes ao Ollama",
         "Parametros de inferencia (temperature, max_tokens) enviados no nivel raiz do JSON",
         "Movidos para o dict 'options'; 'max_tokens' renomeado para 'num_predict' conforme API Ollama"],

        ["B-02", "CRITICO", "ollama_client.py",
         "'Event loop is closed' na segunda mensagem enviada",
         "Incompatibilidade fundamental entre aiohttp ClientSession cacheada e criacao/fechamento de event loops por mensagem no Windows+Tkinter",
         "Eliminacao completa de asyncio e aiohttp; reescrita para requests.post sincrono com stream=True em background thread"],

        ["B-03", "CRITICO", "app.py + chat_window.py",
         "App congela ao clicar 'Clear Chat'",
         "Recursao circular: clear_chat() -> app.new_conversation() -> chat_window.clear_chat()",
         "Removida chamada a self.chat_window.clear_chat() de new_conversation(); relacao agora e unidirecional (UI chama backend)"],

        ["B-04", "ALTO", "semantic_cache.py",
         "TypeError: add() got unexpected keyword 'embedding'",
         "Assinatura de add() no repositorio principal nao tinha o parametro 'embedding'",
         "Adicionado parametro opcional 'embedding: Optional[np.ndarray] = None' e guard 'conn = None' em blocos finally"],

        ["B-05", "ALTO", "semantic_cache.py",
         "Cache envenado — mensagens de erro retornadas como respostas validas",
         "Erro HTTP 500 cacheado antes da correcao B-01; sem discriminacao entre erros e respostas validas",
         "Limpeza manual do banco de cache; guard 'not full_response.startswith(\"⚠\")' antes de cachear"],

        ["B-06", "ALTO", "chat_window.py",
         "IndentationError: unexpected indent (linha 346)",
         "Corpo de on_focus_out() substituido acidentalmente por trecho de export_chat_to_pdf()",
         "Restaurada logica de placeholder em on_focus_out(); adicionada declaracao ausente de export_chat_to_pdf()"],

        ["B-07", "MEDIO", "chat_window.py",
         "AttributeError: 'ChatWindow' has no attribute 'toggle_recording'",
         "Tres metodos de gravacao de voz completamente ausentes no arquivo",
         "Inseridos toggle_recording(), _stop_recording() e _process_audio() com suporte a sounddevice"],

        ["B-08", "MEDIO", "chat_window.py",
         "AttributeError: 'ChatWindow' has no attribute 'send_message'",
         "Sete metodos core ausentes (send_message, _generate_in_thread, generate_response, _schedule_ui, add_message, update_response, _generate_async)",
         "Reescrita completa e insercao de todos os metodos ausentes"],

        ["B-09", "MEDIO", "chat_window.py",
         "Area de chat editavel pelo usuario",
         "ScrolledText sem state='disabled', permitindo edicao direta do historico",
         "Definido state='disabled' apos mensagem de boas-vindas; toggle normal/disabled ao redor de cada insercao"],

        ["B-10", "BAIXO", "utils/logger.py",
         "Handlers duplicados apos recarregamento do modulo",
         "setup_logger() adicionava handler toda vez que era chamado sem verificar existencia",
         "Guard 'if logger.handlers: return logger' adicionado no inicio de setup_logger()"],
    ]
    story.append(make_table(bugs[0], bugs[1:],
                            col_widths=[1.2 * cm, 1.8 * cm, 3 * cm, 4 * cm, 4 * cm, 3 * cm]))


def build_config(story, styles):
    section(story, "11. Configuracao (config.json)", styles)
    body(story,
         "Arquivo de configuracao persistente em JSON no diretorio raiz do projeto. "
         "Gerenciado pela classe Config (utils/config.py).", styles)

    config_items = [
        ["Chave", "Tipo", "Valor Padrao", "Descricao"],
        ["theme", "str", "\"dark\"", "Tema da interface: 'dark' ou 'light'"],
        ["performance_mode", "str", "\"performance\"", "Modo de desempenho da aplicacao"],
        ["cache_enabled", "bool", "true", "Ativa/desativa o cache semantico"],
        ["max_tokens", "int", "2048", "Maximo de tokens por resposta (num_predict)"],
        ["temperature", "float", "0.7", "Temperatura de inferencia (0.1-1.0)"],
        ["voice_enabled", "bool", "true", "Habilita entrada por voz (Whisper)"],
        ["model", "str", "\"qwen2.5:latest\"", "Modelo LLM padrao ao iniciar"],
    ]
    story.append(make_table(config_items[0], config_items[1:],
                            col_widths=[4 * cm, 2 * cm, 4 * cm, 7 * cm]))

    story.append(Spacer(1, 6))
    body(story, "Estado atual do arquivo config.json:", styles)
    story.append(Paragraph(
        '{<br/>&nbsp;&nbsp;&nbsp;&nbsp;"theme": "dark",<br/>'
        '&nbsp;&nbsp;&nbsp;&nbsp;"performance_mode": "performance",<br/>'
        '&nbsp;&nbsp;&nbsp;&nbsp;"cache_enabled": true,<br/>'
        '&nbsp;&nbsp;&nbsp;&nbsp;"max_tokens": 2048,<br/>'
        '&nbsp;&nbsp;&nbsp;&nbsp;"temperature": 0.7,<br/>'
        '&nbsp;&nbsp;&nbsp;&nbsp;"voice_enabled": true,<br/>'
        '&nbsp;&nbsp;&nbsp;&nbsp;"model": "qwen2.5:latest"<br/>}',
        styles["code"]
    ))


def build_roadmap(story, styles):
    section(story, "12. Roadmap e Proximas Fases", styles)
    body(story,
         "Plano de evolucao identificado na analise tecnica especializada. "
         "Fase 1 ja concluida; fases subsequentes planejadas.", styles)

    roadmap = [
        ["Fase", "Status", "Componentes", "Descricao"],
        ["Fase 1", "CONCLUIDA", "OllamaClient, ModelManager, SessionManager, ChatWindow",
         "Historico multi-turno; gestao de modelos com perfis; persistencia de sessoes em SQLite; correcao de todos os bugs criticos; eliminacao de asyncio"],
        ["Fase 2", "PLANEJADA", "ChatWindow, Config",
         "UI para configuracao de system prompt; browser de historico de sessoes anteriores; tooltips com info de modelo (VRAM, capacidades)"],
        ["Fase 3", "PLANEJADA", "SessionManager, app.py",
         "Retomada de sessao anterior ao iniciar; busca full-text no historico; exportacao de sessao especifica para PDF"],
        ["Fase 4", "PLANEJADA", "ModelManager, OllamaClient",
         "Download de modelos diretamente pela UI; auto-selecao de modelo por VRAM disponivel; ajuste de temperatura por slider na UI"],
        ["Fase 5", "PLANEJADA", "VoiceHandler, ChatWindow",
         "Lazy loading do Whisper (evitar atraso na inicializacao); feedback visual de gravacao; suporte a idiomas multiplos no Whisper"],
        ["Fase 6", "PLANEJADA", "Novo modulo: RAG",
         "Ingestao de documentos locais (PDF, TXT); busca semantica em base de conhecimento pessoal; resposta contextualizada com fontes"],
    ]
    story.append(make_table(roadmap[0], roadmap[1:],
                            col_widths=[1.8 * cm, 2.5 * cm, 5 * cm, 7.7 * cm]))


def build_install(story, styles):
    section(story, "13. Instrucoes de Instalacao e Execucao", styles)

    subsection(story, "Pre-requisitos", styles)
    bullet_list(story, [
        "Python 3.10+ instalado e no PATH",
        "NVIDIA GPU com CUDA 11.8+ (ou CPU para modo sem GPU)",
        "Ollama instalado e rodando (ollama serve)",
        "Pelo menos um modelo instalado: ollama pull qwen2.5:latest",
    ], styles)

    subsection(story, "Instalacao (GPU — CUDA 11.8)", styles)
    story.append(Paragraph(
        "# 1. Criar e ativar ambiente virtual<br/>"
        "python -m venv venv<br/>"
        "venv\\Scripts\\activate<br/><br/>"
        "# 2. Instalar PyTorch com CUDA<br/>"
        "pip install torch==2.2.0+cu118 torchaudio==2.2.0+cu118 --index-url https://download.pytorch.org/whl/cu118<br/><br/>"
        "# 3. Instalar demais dependencias<br/>"
        "pip install -r requirements.txt<br/><br/>"
        "# 4. Executar a aplicacao<br/>"
        "python app.py",
        styles["code"]
    ))

    subsection(story, "Instalacao (CPU only)", styles)
    story.append(Paragraph(
        "pip install -r requirements_cpu.txt<br/>"
        "python app.py",
        styles["code"]
    ))

    subsection(story, "Estrutura de Diretorios", styles)
    story.append(Paragraph(
        "Chat Ia Local/<br/>"
        "&nbsp;&nbsp;app.py&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Controlador principal<br/>"
        "&nbsp;&nbsp;config.json&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Configuracao persistente<br/>"
        "&nbsp;&nbsp;requirements.txt&nbsp;&nbsp;&nbsp;# Dependencias GPU<br/>"
        "&nbsp;&nbsp;backend/<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;ollama_client.py&nbsp;&nbsp;# Cliente Ollama sincrono<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;semantic_cache.py&nbsp;# Cache semantico SQLite<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;session_manager.py # Persistencia de sessoes<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;model_manager.py&nbsp;&nbsp;# Catalogo e gestao de modelos<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;voice_handler.py&nbsp;&nbsp;# Transcricao Whisper<br/>"
        "&nbsp;&nbsp;gui/<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;chat_window.py&nbsp;&nbsp;&nbsp;&nbsp;# Interface principal<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;styles.py&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Constantes visuais<br/>"
        "&nbsp;&nbsp;utils/<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;config.py&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Gestao de config.json<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;logger.py&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Configuracao de logging<br/>"
        "&nbsp;&nbsp;data/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# sessions.db (auto-criado)<br/>"
        "&nbsp;&nbsp;cache/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# chat_cache.db (auto-criado)<br/>"
        "&nbsp;&nbsp;logs/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Arquivos de log",
        styles["code"]
    ))


# ── Build PDF ──────────────────────────────────────────────────────────────

def main():
    global styles_cache

    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title="Local Chat IA — Relatorio Tecnico",
        author="JFWOH",
        subject="Especificacoes tecnicas do projeto Local Chat IA v1.1.0",
    )

    styles_cache = build_styles()
    story = []

    build_cover(story, styles_cache)
    build_toc(story, styles_cache)
    build_overview(story, styles_cache)
    story.append(PageBreak())
    build_architecture(story, styles_cache)
    story.append(PageBreak())
    build_backend(story, styles_cache)
    story.append(PageBreak())
    build_gui(story, styles_cache)
    build_app(story, styles_cache)
    story.append(PageBreak())
    build_models(story, styles_cache)
    build_schema(story, styles_cache)
    story.append(PageBreak())
    build_stack(story, styles_cache)
    build_flow(story, styles_cache)
    story.append(PageBreak())
    build_bugs(story, styles_cache)
    story.append(PageBreak())
    build_config(story, styles_cache)
    build_roadmap(story, styles_cache)
    story.append(PageBreak())
    build_install(story, styles_cache)

    doc.build(story)
    print(f"Relatorio gerado: {OUTPUT}")


if __name__ == "__main__":
    main()
