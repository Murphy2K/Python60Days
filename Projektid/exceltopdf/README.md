# exceltopdf

Exceli arvete (invoice) teisendamine PDF-failideks.
Kasutab pandasit andmete lugemiseks ja fpdf-i PDF-i loomiseks.

## Sõltuvused
- Python 3
- `pandas`, `fpdf2`, `openpyxl`, `glob`

## Seadistamine ja käivitamine
```bash
python -m venv venv
source venv/bin/activate
pip install pandas fpdf2 openpyxl

python exceltopdf.py
```
