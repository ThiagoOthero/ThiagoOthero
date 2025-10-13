# 🧰 File Tools

Automatizações simples em **Python** para facilitar o dia a dia com arquivos.  
Contém scripts para **organizar pastas automaticamente** e **unir múltiplos PDFs** em um único documento final.

---

## 📌 Projetos incluídos

### 🗂️ 2.  PDF Merger

Este script automatiza a **união de múltiplos arquivos PDF** em um único documento final, preservando a ordem alfabética dos arquivos dentro da pasta.

## ⚙️ Como funciona
1. O script busca automaticamente todos os arquivos `.pdf` dentro da pasta `arquivos/`.
2. Ordena os nomes dos arquivos em ordem alfabética.
3. Faz a junção e gera o arquivo final **"PDF Final.pdf"** no diretório principal.

## 🚀 Como usar
1. Crie uma pasta chamada `arquivos` no mesmo diretório do script.
2. Coloque dentro dela todos os PDFs que deseja unir.
3. Execute o script com:
   ```bash
   python merge_pdfs.py

**Tecnologias utilizadas:**
- Python   
- PyPDF2 
- Tkinter (para seleção de pasta)

OS (módulo padrão do Python)

### 🗂️ 2. File Organizer
Organiza automaticamente os arquivos de uma pasta, criando subpastas conforme suas extensões (ex: imagens, planilhas, PDFs, CSVs).

**Como funciona:**
- Abre uma janela para selecionar a pasta desejada.
- Identifica os tipos de arquivos existentes.
- Cria subpastas automaticamente (`imagens`, `planilhas`, `pdfs`, `csv`).
- Move cada arquivo para a pasta correspondente.

**Tecnologias utilizadas:**
- Python   
- OS (módulo padrão do Python)  
- Tkinter (para seleção de pasta)

**Uso:**
```bash
python organize_files.py
