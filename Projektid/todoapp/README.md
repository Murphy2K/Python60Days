# todoapp

To-do rakendus kolmes versioonis:
- **CLI** (`cli.py`) – käsurea versioon
- **GUI** (`gui.py`) – graafiline liides (FreeSimpleGUI)
- **Web** (`web/web.py`) – veebirakendus (Streamlit)

## Sõltuvused
- Python 3
- `FreeSimpleGUI` (GUI versioon)
- `streamlit` (web versioon)

## Seadistamine ja käivitamine
```bash
python -m venv venv
source venv/bin/activate

# CLI
python cli.py

# GUI
pip install FreeSimpleGUI
python gui.py

# Web
pip install streamlit
streamlit run web/web.py
```
