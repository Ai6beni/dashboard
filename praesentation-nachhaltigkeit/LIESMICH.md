# Präsentation „Nachhaltigkeit – Erkundungsauftrag“

## Welche Datei?
- **`Nachhaltigkeit_Sparkasse_Leipzig.pptx`** – PowerPoint-Version (Folien mit sanften Überblendungen, ohne die Bewegungs-Animationen).
- **`Nachhaltigkeit_Sparkasse_Leipzig.pdf`** – zum Ansehen, Drucken oder Verschicken.
- **`index.html`** – die voll animierte Version mit Intro und Sound (empfohlen zum Präsentieren).

## Animierte Version starten
1. Den ganzen Ordner `praesentation-nachhaltigkeit` herunterladen.
2. `index.html` doppelklicken (am besten in Chrome oder Edge).
3. Auf **„Präsentation starten“** klicken → Vollbild + animiertes Sparkassen-Intro mit Sound.

Läuft komplett offline – Schriften, Icons und Bilder sind eingebaut.

## Steuerung
| Taste | Funktion |
|---|---|
| `→` / Leertaste / Klick / Presenter-Klicker | Weiter |
| `←` | Zurück |
| `F` | Vollbild an/aus |
| `M` | Ton an/aus |
| `I` | Intro nochmal abspielen |
| `Pos1` / `Ende` | Erste / letzte Folie |

Tipp: `index.html?nointro` öffnet direkt ohne Intro, `index.html#5` springt zu Folie 5.

## Videos einfügen
Lege deine Videodateien in den Ordner `media/`:
- `media/video.mp4` → Video auf Folie 4 (Hochformat, im Handy-Rahmen)
- `media/sdg-video.mp4` → „Erklärvideo abspielen“ auf Folie 3

## Ändern
Texte stehen in `_src/template.html`. Danach `python3 _src/build.py` ausführen – das erzeugt die `index.html` neu.
