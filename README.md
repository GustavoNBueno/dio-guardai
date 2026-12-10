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
```

## 🛠️ Tecnologias Utilizadas
- Python 3 — Linguagem principal do agente e automação de leitura de arquivos.

- Google GenAI SDK (google-genai) — Execução da análise de segurança via modelo Gemini.

- Rich — Formatação visual de saída no terminal e renderização de Markdown.

- python-dotenv — Carregamento seguro de variáveis de ambiente a partir do arquivo .env.

- OWASP Top 10 & CWE — Base conceitual para identificação e categorização de riscos.

## ⚙️ Instalação e Configuração
1. Clone o repositório
```
git clone [https://github.com/GustavoNBueno/guardai-security-agent.git](https://github.com/GustavoNBueno/guardai-security-agent.git)
cd guardai-security-agent
```
2. Crie e ative um ambiente virtual
- Windows:
```
py -m venv venv
.\venv\Scripts\activate
```
- Linux/Mac
```
python3 -m venv venv
source venv/bin/activate
```
3. Instale as dependências
```
pip install -r requirements.txt
```
4. Configure a chave da API
Crie um arquivo .env na raiz do projeto
```
GEMINI_API_KEY=sua_chave_do_google_ai_studio
```
⚠️ Importante: Nunca faça commit do seu arquivo .env nem exponha chaves de API reais no repositório.

## 🚀 Como Executar
Para rodar a auditoria no diretório de exemplo incluído no projeto:
```
python src/main.py ./exemplos_vulneraveis
```
Para escanear qualquer outra pasta de código local:
```
python src/main.py "C:\caminho\para\outro\projeto"
```
Ao final da execução, o agente exibirá os achados no terminal e criará o arquivo RELATORIO_GUARDAI.md na raiz do projeto.

## 🔍 Exemplo de Falhas Detectadas no Cenário de Teste
- O arquivo exemplos_vulneraveis/app_inseguro.py foi criado para validar a detecção de falhas comuns:

- Credencial Hardcoded — Chave secreta exposta diretamente no código-fonte.

- SQL Injection (CWE-89) — Montagem de consulta SQL via f-string com entrada de usuário.

- OS Command Injection (CWE-78) — Execução de comando de sistema operacional com shell=True e parâmetro dinâmico.

- Criptografia Fraca (CWE-328) — Uso de MD5 para hash de senhas.

## 📈 Próximas Evoluções (Roadmap)
[ ] Adicionar opção de auto-correção com criação automática de backup antes de alterar arquivos.

[ ] Integrar execução via GitHub Actions para auditar Pull Requests automaticamente.

[ ] Suportar modelos locais via Ollama para análises 100% offline.

[ ] Exportar resultados também em formato JSON ou SARIF.

📄 Licença
Este projeto foi desenvolvido para fins educacionais e de portfólio no âmbito dos bootcamps da DIO.
