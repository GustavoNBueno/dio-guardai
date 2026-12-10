import os
from google import genai
from google.genai import types

SYSTEM_PROMPT = """
Você é o GuardAI, um engenheiro sênior de AppSec (Segurança de Aplicações).
Analise o código fornecido em busca de vulnerabilidades reais (OWASP Top 10, CWE, segredos hardcoded, SQLi, XSS, Command Injection, Path Traversal, criptografia fraca, etc.).

Responda estritamente em Markdown estruturado contendo:
1. **Resumo de Risco:** (Crítico, Alto, Médio, Baixo ou Seguro)
2. **Vulnerabilidades Encontradas:**
   - Nome da falha + CWE correspondente
   - Trecho vulnerável
   - Impacto prático da exploração
3. **Código Corrigido:** Forneça o bloco completo do arquivo já corrigido e seguro.

Se o arquivo não tiver falhas relevantes, informe que está seguro e dê apenas boas práticas curtas.
"""

def analisar_codigo(caminho: str, conteudo: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Variável GEMINI_API_KEY não encontrada no arquivo .env")

    client = genai.Client(api_key=api_key)
    prompt_usuario = f"Arquivo: `{caminho}`\n\n```\n{conteudo}\n```"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt_usuario,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.2,
        ),
    )
    return response.text
