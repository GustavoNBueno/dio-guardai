import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from scanner import coletar_arquivos
from analyzer import analisar_codigo

load_dotenv()
console = Console()

def main():
    diretorio = sys.argv[1] if len(sys.argv) > 1 else "./exemplos_vulneraveis"
    console.print(f"\n[bold cyan]🛡️ GuardAI iniciado[/bold cyan] — Analisando: [yellow]{diretorio}[/yellow]\n")

    arquivos = coletar_arquivos(diretorio)
    if not arquivos:
        console.print("[red]Nenhum arquivo suportado encontrado.[/red]")
        return

    relatorio_final = ["# Relatório de Auditoria — GuardAI\n"]

    for item in arquivos:
        console.print(f"[bold]Analisando:[/bold] {item['caminho']}...")
        resultado = analisar_codigo(item["caminho"], item["conteudo"])
        console.print(Markdown(resultado))
        console.print("-" * 60)

        relatorio_final.append(f"## Arquivo: `{item['caminho']}`\n\n{resultado}\n\n---\n")

    with open("RELATORIO_GUARDAI.md", "w", encoding="utf-8") as f:
        f.writelines(relatorio_final)

    console.print("\n[bold green]✅ Auditoria concluída! Relatório salvo em RELATORIO_GUARDAI.md[/bold green]")

if __name__ == "__main__":
    main()
