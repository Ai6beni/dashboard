# Präsentation „Nachhaltigkeit – Erkundungsauftrag“

Design: **Waldgrün & Gold**, mit Farn, Goldrahmen, Goldstaub, fallenden Blättern und animiertem Sparkassen-Intro.

## Welche Datei?
- **`index.html`** – die beste Version: voll animiert, mit Intro und Sound. Du klickst selbst weiter. **Empfohlen zum Präsentieren.**
- **`Nachhaltigkeit_Sparkasse_Leipzig.pptx`** – PowerPoint, **animiert**: Jede Folie spielt ihre Animation automatisch ab. Du klickst wie gewohnt weiter.
- **`Nachhaltigkeit_Sparkasse_Leipzig.mp4`** – die ganze Präsentation als **Video** (läuft von allein, ca. 2½ Minuten, ohne Ton). Läuft auf jedem Handy, Laptop oder Fernseher.
- **`Nachhaltigkeit_Sparkasse_Leipzig.pdf`** – zum Ansehen, Drucken oder Verschicken (ohne Animation).

## Animierte HTML-Version starten
1. Den ganzen Ordner `praesentation-nachhaltigkeit` herunterladen.
2. `index.html` doppelklicken (am besten in Chrome oder Edge).
3. **„Präsentation starten“** klicken → Vollbild und Sparkassen-Intro mit Sound.
   Oder **„Automatisch ablaufen lassen“** → die Folien wechseln von selbst.

Läuft komplett offline. Schriften, Icons und Bilder sind eingebaut.

## Steuerung (HTML)
| Taste | Funktion |
|---|---|
| `→` / Leertaste / Klick / Presenter-Klicker | Weiter |
| `←` | Zurück |
| `A` | Automatisch weiter an/aus |
| `F` | Vollbild an/aus |
| `M` | Ton an/aus |
| `I` | Intro nochmal abspielen |
| `Pos1` / `Ende` | Erste / letzte Folie |

Tipp: `index.html?nointro` öffnet direkt ohne Intro, `index.html#5` springt zu Folie 5.

## PowerPoint-Hinweise
- Die Präsentation mit **F5** (Bildschirmpräsentation) starten. Erst dann laufen die Animationen.
- Weiter mit `→`, Leertaste oder Klicker. Ein Mausklick auf die Folie kann das Video pausieren.
- In der Bearbeitungsansicht zeigen die kleinen Vorschaubilder den Anfang der Animation. Das ist normal.

## Videos einfügen (nur HTML)
Lege deine Videodateien in den Ordner `media/`:
- `media/video.mp4` → Video auf Folie 4 (Hochformat, im Handy-Rahmen)
- `media/sdg-video.mp4` → „Erklärvideo ansehen“ auf Folie 3

## Ändern
Texte stehen in `_src/template.html`. Danach `python3 _src/build.py` ausführen. Das erzeugt die `index.html` neu.
