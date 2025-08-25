# 🐓 AviTalk – Sprint 1

Chat especialista em **avicultura de postura**, utilizando áudios como base de conhecimento.  
Stack principal: **Python**, **Whisper**, **yt-dlp**.

---

## 📂 Estrutura de Pastas (Sprint 1)

avitalk/
├── data/
│ ├── audio/ # áudios baixados do YouTube (não versionar no Git)
│ └── transcripts/ # textos transcritos (Whisper) – podem ser versionados
├── modules/
│ ├── audio_loader.py # baixa apenas o áudio do YouTube
│ └── transcriber.py # roda Whisper e gera transcrições
├── requirements.txt # libs usadas nesta sprint
└── README.md

---

## ⚙️ Pré-requisitos

- Python 3.10+
- pip atualizado
- FFmpeg instalado e configurado no PATH (necessário para Whisper)

---

## 🚀 Setup

### 1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/avitalk.git
cd avitalk
```

### 2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```

### 3. Instale as dependências:

```bash
pip install -r requirements.txt
```

### 📌 Observações sobre versionamento

**Versionar no Git:**

- Código-fonte (modules/)
- Transcrições leves (data/transcripts/)
- README, requirements e logs opcionais (data/audio/audio_sources.json)

**Não versionar no Git:**

- Áudios baixados (data/audio/)
- Arquivos de base vetorial e embeddings (data/db/)
- Vídeos (se houver)

**Para facilitar, configure um .gitignore conforme abaixo:**

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
*.env
.venv/
venv/
*.egg-info/

# IDEs
.vscode/
.idea/

# Dados pesados / multimídia
data/audio/
data/db/
*.faiss

# Logs temporários
*.tmp
*.temp

# Sistema operacional
.DS_Store
Thumbs.db
```
