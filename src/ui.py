"""
Interface de Usuário em Terminal (TUI) estilo Claude Code para a Mission Control AI.
Usa Rich para formatação de painéis e tabelas, e prompt-toolkit para inputs.
"""
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from prompt_toolkit import PromptSession
from prompt_toolkit.styles import Style
import pyfiglet
from datetime import datetime

console = Console()

# Estilo para o cursor do prompt-toolkit (Verde esmeralda para a trilha AgroSat)
session = PromptSession(style=Style.from_dict({
    "prompt": "#10B981 bold"  # Emerald Green
}))

def show_banner():
    """Exibe o banner ASCII colorido no início e no comando /clear."""
    banner_text = pyfiglet.figlet_format("AgroSat TUI", font="ansi_shadow")
    console.print(Text(banner_text, style="bold #10B981"))

    menu_info = (
        "[bold #10B981]🛰️  AgroSat-1 Mission Control AI[/bold #10B981] — FIAP Global Solution 2026.1\n"
        "Sistema avançado de telemetria orbital conectado ao Agronegócio Brasileiro.\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "💡  [bold #06B6D4]Comandos Úteis:[/bold #06B6D4]\n"
        "  [bold]/status[/]           Visualiza a telemetria atualizada e alertas lógicos do satélite.\n"
        "  [bold]/cenario <nome>[/]   Muda o estado do satélite para testes de crise e alertas.\n"
        "  [bold]/help[/]             Lista os cenários de simulação de crises disponíveis e comandos.\n"
        "  [bold]/about[/]            Detalha as personas agrícolas e a proposta de valor do projeto.\n"
        "  [bold]/clear[/]            Limpa a tela do console e exibe o cabeçalho novamente.\n"
        "  [bold]/exit[/]             Encerra a sessão de controle de missão.\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "[dim]Ou faça qualquer pergunta técnica em linguagem natural à IA de missão.[/dim]"
    )
    console.print(Panel(menu_info, border_style="#10B981", padding=(0, 1)))

def show_telemetria(resultado):
    """Renderiza a tabela de telemetria com alertas coloridos."""
    dados = resultado["dados"]
    alertas_info = resultado["alertas"]
    status = alertas_info["status_geral"]

    # Cor do status geral
    status_color = {"NOMINAL": "#10B981", "AVISO": "#F59E0B", "CRITICO": "#EF4444"}.get(status, "#10B981")
    status_icon = {"NOMINAL": "✅", "AVISO": "⚠️ ", "CRITICO": "🔴"}.get(status, "✅")

    # Tabela de telemetria
    table = Table(
        title=f"[bold]🛰️  AgroSat-1 — Ciclo Orbital #{dados.get('ciclo', 1)} | {datetime.now().strftime('%H:%M:%S')}[/bold]",
        show_header=True,
        header_style="bold #06B6D4",
        border_style="#10B981",
        title_style="bold white"
    )
    table.add_column("Parâmetro", style="cyan", justify="right", min_width=30)
    table.add_column("Valor", justify="left", min_width=20)
    table.add_column("Status", justify="center", min_width=10)

    def get_status_cell(ok, warn=None, crit=None):
        if crit:
            return f"[bold #EF4444]🔴 CRÍTICO[/]"
        elif warn:
            return f"[bold #F59E0B]⚠️  AVISO[/]"
        return f"[bold #10B981]✅ OK[/]"

    temp = dados.get("temperatura_payload", 0)
    bateria = dados.get("bateria", 100)
    ndvi = dados.get("ndvi_calibration", 1)
    armazenamento = dados.get("armazenamento", 0)
    atitude = dados.get("estabilidade_atitude", 0)
    downlink = dados.get("downlink_ativo", True)

    table.add_row("Temperatura do Payload Óptico", f"{temp:.1f}°C",
                  get_status_cell(True, temp > 40, temp > 55))
    table.add_row("Nível de Bateria", f"{bateria:.1f}%",
                  get_status_cell(True, crit=bateria < 20))
    table.add_row("Calibração NDVI (Vigor Vegetativo)", f"{ndvi:.2f}",
                  get_status_cell(True, ndvi < 0.40))
    table.add_row("Buffer de Armazenamento", f"{armazenamento:.1f}%",
                  get_status_cell(True, crit=armazenamento > 90 and not downlink))
    table.add_row("Desvio de Atitude (Nadir)", f"{atitude:.3f}°",
                  get_status_cell(True, crit=atitude > 0.15))
    table.add_row("Janela de Downlink", "ATIVA ✅" if downlink else "INATIVA ❌",
                  get_status_cell(downlink, crit=not downlink and armazenamento > 90))

    console.print(table)
    console.print(f"\n[bold {status_color}]{status_icon} STATUS GERAL: {status}[/bold {status_color}]")

    # Mostra alertas se houver
    if alertas_info["alertas"]:
        for alerta in alertas_info["alertas"]:
            cor = "#EF4444" if alerta["nivel"] == "CRITICO" else "#F59E0B"
            console.print(Panel(
                f"[bold]{alerta['mensagem']}[/bold]\nParâmetro: {alerta['parametro']} | Valor: {alerta['valor']} | Limite: {alerta['threshold']}",
                border_style=cor, title=f"[bold {cor}]ALERTA {alerta['nivel']}[/]"
            ))
        for acao in alertas_info["acoes_mitigacao"]:
            console.print(f"  [bold #10B981]{acao}[/bold #10B981]")

def show_ia_response(resultado):
    """Exibe a resposta da IA em um painel estilizado."""
    console.print(Panel(
        resultado["resposta_ia"],
        title="[bold #6366F1]🤖 AgroSat-1 Mission AI — Análise de Voo[/bold #6366F1]",
        border_style="#6366F1",
        padding=(1, 2)
    ))

def show_help():
    """Exibe o menu de ajuda com cenários disponíveis."""
    help_text = (
        "[bold #06B6D4]📋 COMANDOS DISPONÍVEIS:[/bold #06B6D4]\n\n"
        "  [bold]/status[/]                    → Exibe telemetria atual + resposta da IA\n"
        "  [bold]/cenario nominal[/]           → Operação perfeita de rotina\n"
        "  [bold]/cenario superaquecimento[/]  → Payload óptico a 58.5°C (threshold > 55°C)\n"
        "  [bold]/cenario bateria_critica[/]   → Bateria a 14.5% (threshold < 20%)\n"
        "  [bold]/cenario instabilidade_atitude[/] → Desvio de 0.222° (threshold > 0.15°)\n"
        "  [bold]/cenario armazenamento_cheio[/]   → Buffer 96.5% + downlink OFF\n"
        "  [bold]/about[/]                    → Exibe as personas e proposta de valor\n"
        "  [bold]/clear[/]                    → Limpa tela\n"
        "  [bold]/exit[/]                     → Sair\n\n"
        "[dim]Ou faça uma pergunta diretamente: ex. 'O que acontece se a bateria chegar a zero?'[/dim]"
    )
    console.print(Panel(help_text, border_style="#06B6D4", title="[bold]AJUDA[/bold]"))

def show_about():
    """Exibe as personas e a proposta de valor do projeto."""
    about_text = (
        "[bold #10B981]🛰️  AgroSat-1 — Proposta de Valor[/bold #10B981]\n\n"
        "[bold]Problema Resolvido:[/bold] Lacuna de informação ágil para manejo de precisão e "
        "gestão de riscos climáticos em fazendas brasileiras.\n\n"
        "[bold]Personas Atendidas:[/bold]\n"
        "  • [bold]Produtor Rural / Engenheiro Agrônomo Cooperado:[/bold] Usa NDVI e mapas de "
        "evapotranspiração para fertilizantes em taxa variável.\n"
        "  • [bold]Corretor de Seguro Agrícola:[/bold] Usa o histórico multiespectral para "
        "comprovar secas e emitir laudos automatizados de quebra de safra.\n\n"
        "[bold]Métricas de Impacto (anual):[/bold]\n"
        "  • 4.2 milhões de hectares monitorados contra pragas (MT + GO)\n"
        "  • 15% de redução no desperdício de água em pivôs inteligentes (MG)\n"
        "  • R$ 180 milhões em seguros liberados em < 48h para agricultores\n\n"
        "[bold]Modelo de Negócio:[/bold] DaaS (Dados-como-Serviço) via assinatura B2B SaaS."
    )
    console.print(Panel(about_text, border_style="#10B981", title="[bold]SOBRE O PROJETO[/bold]"))

def run_cli():
    """Loop principal da interface de terminal."""
    from src.engine import analisar_telemetria
    from src.telemetria import configurar_cenario, simular_drift, ler_estado

    show_banner()

    while True:
        try:
            user_input = session.prompt("\n🌿 AgroSat-1 › ").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[bold #10B981]👋 Encerrando Mission Control AI. Até logo![/bold #10B981]")
            break

        if not user_input:
            continue

        cmd = user_input.lower()

        if cmd in ("/exit", "/quit", "exit", "quit"):
            console.print("\n[bold #10B981]👋 Encerrando Mission Control AI. Até logo![/bold #10B981]")
            break

        elif cmd == "/clear":
            console.clear()
            show_banner()

        elif cmd == "/help":
            show_help()

        elif cmd == "/about":
            show_about()

        elif cmd == "/status":
            with console.status("[bold #10B981]Consultando telemetria e IA...[/]", spinner="earth"):
                resultado = analisar_telemetria()
            show_telemetria(resultado)
            show_ia_response(resultado)

        elif cmd.startswith("/cenario "):
            nome = cmd.replace("/cenario ", "").strip()
            cenarios_validos = ["nominal", "superaquecimento", "bateria_critica",
                                "instabilidade_atitude", "armazenamento_cheio"]
            if nome in cenarios_validos:
                configurar_cenario(nome)
                console.print(f"\n[bold #F59E0B]🎬 Cenário '[bold]{nome}[/bold]' ativado![/bold #F59E0B]")
                console.print("[dim]Use /status para ver a telemetria e análise da IA.[/dim]")
            else:
                console.print(f"[bold #EF4444]❌ Cenário '{nome}' não encontrado. Use /help para ver os disponíveis.[/bold #EF4444]")

        else:
            # Pergunta livre para a IA
            with console.status("[bold #6366F1]Consultando AgroSat Mission AI...[/]", spinner="dots"):
                resultado = analisar_telemetria(pergunta_usuario=user_input)
            show_ia_response(resultado)