# 1. Leggiamo i brani
from pathlib import Path
import spacy
import folium

cartella = Path(__file__).resolve().parent
file = cartella / "brani.txt"
testo = file.read_text(encoding="utf-8")
print(testo)

# 2. Analizziamo il testo
nlp = spacy.load("it_core_news_sm")
documento = nlp(testo)

# 3. Stampiamo le entità
for entita in documento.ents:
    print(entita.text, entita.label_)

# 4. Raccogliamo i possibili luoghi
candidati = []
for entita in documento.ents:
    if entita.label_ == "LOC":
        candidati.append(entita.text)
print("Luoghi proposti", candidati)

# 5. Dopo la lettura scegliamo i tre paesi e le loro coordinate
nuoro = [40.321, 9.330]
mamojada = [40.215, 9.282]
fonni = [40.120, 9.254]

# 6. Creiamo la mappa e i primi due punti
mappa = folium.Map(location=[40.22, 9.29], zoom_start=10)
folium.Marker(nuoro, popup="Nuoro").add_to(mappa)
folium.Marker(mamojada, popup="Mamojada").add_to(mappa)

# 7. Aggiungi qui il punto di Fonni e una citazione
messaggio = "Fonni — la condusse a Fonni"
folium.Marker(fonni, popup=messaggio).add_to(mappa)

# 8. Salviamo la pagina in una cartella dedicata
uscita = cartella / "mappe"
uscita.mkdir(exist_ok=True)
pagina = uscita / "cenere.html"
mappa.save(str(pagina))
print(pagina)
