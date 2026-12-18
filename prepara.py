# 1. Apriamo il documento nella cartella del programma
from pathlib import Path
from odf.opendocument import load
from odf import text, teletype

cartella = Path(__file__).resolve().parent
libro = load(cartella / "deledda_cenere.odt")

# 2. Togliamo le note dalla copia in memoria
note = list(libro.getElementsByType(text.Note))
for nota in note:
    nota.parentNode.removeChild(nota)

# 3. Esaminiamo i primi paragrafi
paragrafi = libro.getElementsByType(text.P)
for p in paragrafi[:5]:
    print(teletype.extractText(p))

# 4. Conserviamo due paragrafi del capitolo I
brani = []
for p in paragrafi:
    riga = teletype.extractText(p).strip()
    if riga.startswith("Cadeva la notte di San Giovanni"):
        brani.append(riga)
    if riga.startswith("Allora Olì, per non morire"):
        brani.append(riga)

# 5. Verifichiamo la selezione
print("Paragrafi scelti", len(brani))
if len(brani) != 2:
    raise SystemExit("Controlla il documento e le parole iniziali.")

# 6. Scriviamo un file di testo
testo = "\n[…]\n".join(brani)
destinazione = cartella / "brani.txt"
destinazione.write_text(testo, encoding="utf-8")
print(destinazione)
