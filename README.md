# 🛡️ GuardAI — Agente Inteligente de Análise e Correção de Vulnerabilidades

Projeto desenvolvido para o desafio de cibersegurança da **DIO** (*Digital Innovation One*), focado na criação de um agente em **Python** capaz de escanear arquivos de código e configuração, identificar falhas de segurança alinhadas ao **OWASP Top 10** e **CWE**, sugerir correções seguras e gerar um relatório consolidado em Markdown.

---

## 🎯 Objetivo do Projeto

Em aplicações reais, falhas simples como consultas SQL concatenadas, comandos do sistema sem sanitização, senhas/chaves hardcoded e algoritmos criptográficos fracos costumam passar despercebidas durante o desenvolvimento rápido.

O **GuardAI** atua como um assistente automatizado de **AppSec (Application Security)** no terminal:
1. Varre diretórios de código ignorando pastas irrelevantes (`venv`, `.git`, `node_modules`, `__pycache__`).
2. Envia os trechos relevantes para um modelo de linguagem (LLM) com instruções técnicas especializadas em segurança ofensiva/defensiva.
3. Classifica o nível de risco, aponta o impacto prático da falha e entrega o código corrigido.
4. Salva todo o diagnóstico em `RELATORIO_GUARDAI.md`.

---

## 🧠 Arquitetura e Fluxo de Execução

```text
[Arquivos Alvo]
      │
      ▼
[src/scanner.py] ──► Filtra extensões e ignora diretórios de ambiente
      │
      ▼
[src/analyzer.py] ──► Aplica prompt de AppSec + API Gemini (google-genai)
      │
      ▼
[src/main.py] ──► Exibe no terminal (Rich) e gera RELATORIO_GUARDAI.md
