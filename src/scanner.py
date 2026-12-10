import os

EXTENSOES_SUPORTADAS = {".py", ".js", ".ts", ".php", ".java", ".sql", ".sh", ".env", ".yml", ".yaml"}
PASTAS_IGNORADAS = {".git", "venv", ".venv", "node_modules", "__pycache__"}

def coletar_arquivos(diretorio_alvo: str) -> list[dict]:
    arquivos_encontrados = []

    for raiz, pastas, arquivos in os.walk(diretorio_alvo):
        pastas[:] = [p for p in pastas if p not in PASTAS_IGNORADAS]

        for nome_arquivo in arquivos:
            _, ext = os.path.splitext(nome_arquivo)
            if ext.lower() in EXTENSOES_SUPORTADAS or nome_arquivo.lower() == "dockerfile":
                caminho_completo = os.path.join(raiz, nome_arquivo)
                try:
                    with open(caminho_completo, "r", encoding="utf-8", errors="ignore") as f:
                        conteudo = f.read()
                    if conteudo.strip():
                        arquivos_encontrados.append({
                            "caminho": caminho_completo,
                            "conteudo": conteudo
                        })
                except OSError as e:
                    print(f"[AVISO] Não foi possível ler {caminho_completo}: {e}")

    return arquivos_encontrados
