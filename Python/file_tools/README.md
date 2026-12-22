# file_tools

Dois scripts pequenos para arquivos do dia a dia.

**merge_pdfs.py** junta todos os PDFs da pasta `arquivos`, em ordem alfabética, em `PDF Final.pdf`.

```bash
pip install pypdf
python merge_pdfs.py
```

**organize_files.py** abre uma janela para escolher a pasta e separa os arquivos em `imagens`, `planilhas`, `pdfs` e `csv`. Só usa a biblioteca padrão do Python.

```bash
python organize_files.py
```
