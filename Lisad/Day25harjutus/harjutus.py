import glob  # Otsib faile vastavalt mustrile (wildcard)
from fpdf import FPDF  # PDF-failide loomise teek
from pathlib import Path  # Failitee töötlemiseks (näiteks nime eraldamine)

from pandas.util import capitalize_first_letter  # Võtab Pandase utiliidist funktsiooni, mis teeb esimese tähe suureks

# Loome ühe PDF-objekti, kuhu kõik lehed lisatakse
pdf = FPDF(orientation="P", unit="mm", format="A4")

# Määrame algse fondi (Times, suurus 12)
pdf.set_font(family="Times", size=12)

# Otsime kõik .txt failid kaustast "Text+Files"
filepaths = glob.glob("Text+Files/*.txt")

# Käime iga leitud faili läbi
for filepath in filepaths:
    # Avame faili ja loeme kogu sisu ühe stringina
    with open(filepath, "r") as file:
        text = file.read()

    # Teeme failinimest nime ilma laiendita
    filename = Path(filepath).stem

    # Lisame PDF-i uue lehe
    pdf.add_page()

    # Määrame pealkirja fondiks suurema ja rasvase
    pdf.set_font(family="Times", size=16, style="B")

    # Muudame esimese tähe suureks (capitalize) ja teeme pealkirja
    Header = filename.capitalize()

    # Lisame pealkirja PDF-i
    pdf.cell(w=0, h=10, txt=f"{Header}", ln=1)

    # Tekstile tagasi tavaline font
    pdf.set_font(family="Times", size=12)

    # Lisame faili sisu PDF-i mitmerealise tekstina
    pdf.multi_cell(w=0, h=10, txt=text)

# Salvestame kogu PDF-i ühe failina
pdf.output("PDFs/loomad.pdf")
