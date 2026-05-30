import sys
import pyfiglet
from rich.console import Console
from rich.align import Align
from rich.text import Text

console = Console()

def generate_banner(text="Mission Control AI", font="ansi_shadow", style="bold #10B981"):
    try:
        banner = pyfiglet.figlet_format(text, font=font)
        return Text(banner, style=style)
    except Exception:
        # Fallback se a fonte não existir
        banner = pyfiglet.figlet_format(text, font="standard")
        return Text(banner, style=style)

def show_default_banner():
    linha1 = pyfiglet.figlet_format("Global Solution", font="ansi_shadow")
    linha2 = pyfiglet.figlet_format("Mission Control AI", font="ansi_shadow")
    
    # Cores inspiradas em Agro: Verde (safra) e Ciano (tecnologia)
    console.print(Align.center(Text(linha1, style="bold #10B981"))) # Emerald Green
    console.print(Align.center(Text(linha2, style="bold #06B6D4"))) # Cyan
    console.print(Align.center(
        Text(" ──  2026.1 · Prompt Engineering and AI · FIAP ── ",
             style="italic #8484A0")
    ))

def main():
    args = sys.argv[1:]
    
    if not args:
        show_default_banner()
        return

    if "--fonts" in args:
        fonts = sorted(pyfiglet.FigletFont.getFonts())
        console.print(f"[bold]Total de fontes disponíveis:[/] {len(fonts)}")
        console.print(", ".join(fonts[:100]) + " ... e muito mais!")
        return

    if "--demo" in args:
        fontes_teste = ["slant", "banner3-D", "standard", "block", "ansi_shadow", "isometric1", "cybermedium", "dotmatrix"]
        for f in fontes_teste:
            console.print(f"\n[bold yellow]Fonte: {f}[/]")
            try:
                console.print(generate_banner("AgroSat", font=f, style="bold #10B981"))
            except Exception as e:
                console.print(f"Erro: {e}")
        return

    if "--font" in args:
        try:
            font_idx = args.index("--font")
            font_name = args[font_idx + 1]
        except (ValueError, IndexError):
            font_name = "ansi_shadow"
            
        text = "Mission Control AI"
        if "--text" in args:
            try:
                text_idx = args.index("--text")
                text = args[text_idx + 1]
            except (ValueError, IndexError):
                pass
                
        console.print(generate_banner(text, font=font_name, style="bold #10B981"))
        return

    # Fallback
    show_default_banner()

if __name__ == "__main__":
    main()
