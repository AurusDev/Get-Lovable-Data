# 📄 Extract Lovable Documentation

Este projeto extrai automaticamente **todo o conteúdo da documentação Lovable (Mintlify)**  
e gera **um PDF consolidado** e **um arquivo Markdown (.md)** para fácil edição.

---

## 🚀 Como usar

### 1. Criar ambiente virtual (opcional, mas recomendado)
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```

### 2. Instalar dependências
```bash
pip install -r requirements.txt
```

### 3. Instalar navegadores Playwright
```bash
playwright install chromium
```

### 4. Executar script
```bash
python lovable_get.py
```

---

## 📂 Saída

Após rodar, você terá:

- `documentacao_lovable.pdf` → versão consolidada em PDF  
- `documentacao_lovable.md` → versão Markdown para edição

---

## 🔧 Notas

Caso queira exportar para **HTML**, **DOCX** ou outros formatos, basta adaptar o script.

> O Playwright renderiza o site com JavaScript, por isso funciona mesmo em docs SPA (Mintlify).
