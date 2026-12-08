# Präsentation „Nachhaltigkeit – Erkundungsauftrag“

Design: **Waldgrün & Gold**, mit Farn, Goldrahmen, Goldstaub, fallenden Blättern und animiertem Sparkassen-Intro.

## Welche Datei?
- **`Nachhaltigkeit_Sparkasse_Leipzig.pptx`** – PowerPoint mit **echten PowerPoint-Animationen** (kein Video): Intro mit Sparkassen-S, Texte gleiten Wort für Wort herein, der Farn wächst und wiegt sich, Goldstaub schwebt, Blätter fallen. Du klickst selbst weiter.
- **`index.html`** – die Browser-Version: voll animiert, mit Intro und Sound. Du klickst ebenfalls selbst weiter.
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
- Mit **F5** (Bildschirmpräsentation) starten. Die Animationen jeder Folie laufen von selbst los, weiter geht es mit Klick, `→`, Leertaste oder Klicker.
- Folie 1 ist das Intro. Es geht nach ca. 5 Sekunden automatisch zur Titelfolie (oder sofort per Klick).
- In der Bearbeitungsansicht ist das Intro-Vorschaubild hell. Das ist das Ende des Intros und normal.
- Die Texte sind als Bilder eingebaut, damit die Schriften überall genau so aussehen. Textänderungen: in `_src/template.html` ändern und neu bauen (siehe unten).

## Videos einfügen (nur HTML)
Lege deine Videodateien in den Ordner `media/`:
- `media/video.mp4` → Video auf Folie 4 (Hochformat, im Handy-Rahmen)
- `media/sdg-video.mp4` → „Erklärvideo ansehen“ auf Folie 3

## Ändern
Texte stehen in `_src/template.html`. Danach `python3 _src/build.py` ausführen. Das erzeugt die `index.html` neu.
