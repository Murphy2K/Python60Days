# newstoemail

Uudiste pärimine NewsAPI-st ja saatmine e-kirjaga.
API-võti on koodist eemaldatud — pead lisama oma võtme.

## Sõltuvused
- Python 3
- `requests`

## Seadistamine ja käivitamine
```bash
python -m venv venv
source venv/bin/activate
pip install requests

python newstoemail.py
```

**NB!** Enne käivitamist asenda `api_key` muutuja oma NewsAPI võtmega.
