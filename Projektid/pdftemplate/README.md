# pdftemplate

PDF-i genereerimine CSV-failist, kasutades fpdf-i.
Iga teema jaoks eraldi leht koos joonte ja päise-jalusega.

## Sõltuvused
- Python 3
- `fpdf2`, `pandas`

## Seadistamine ja käivitamine
```bash
python -m venv venv
source venv/bin/activate
pip install fpdf2 pandas

python pdfmaker.py
```
