# Malen nach Zahlen für FreeGEOS

**Version 1.0.5 (2. Januar 2027):** F1 öffnet die Hilfe jetzt über denselben Weg wie das Fragezeichen in der Titelleiste (`MSG_META_BRING_UP_HELP`) statt über `HelpSendHelpNotification()`.

Version 1.0.4 (29. Dezember 2026): Zusammenführung aus dem GitHub-Stand `9d813a1` (Bildschirmtexte in der Systemschrift, transparentes Info-Logo mit Maske und `GSEndString()`-Endemarke) und der lokalen Runde (KI-Zeile im Info-Fenster, echte GeoWrite-Hilfe `fertig/MALNZH.000`). Das lokale 1.0.3-Paket enthielt die Systemschrift noch nicht und wurde deshalb nicht hochgeladen.

**Version 1.0.1 (28. Dezember 2026):** Im Info-Fenster steht jetzt zusätzlich „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Sonst unverändert gegenüber 1.0.

Macht aus einem Foto eine schwarz-weiße Malvorlage zum Ausdrucken: Umrisse mit
Zahlen und dazu eine Liste der Farben.

![Foto](bilder/foto.png)
![Vorlage](bilder/vorlage.png)
![Ausdruck](bilder/ausdruck.png)

## Installation

`fertig/MALNZ.GEO` in den Ordner `WORLD` kopieren und **Malen nach Zahlen**
öffnen. `MALNZEC.GEO` ist die Fehlerprüf-Version für ein EC-System.

## Bedienung

1. **Foto importieren** (Strg+O): JPG, PNG, GIF oder WEBP. Hochkant
   aufgenommene Handyfotos werden von selbst gedreht, sonst hilft *Drehen*
   (Strg+R).
2. **Farben** (4 bis 24) und **Feinheit** (grob, mittel, fein) wählen. Die
   Vorlage wird jedes Mal neu berechnet. Kommen Farben nach dem Glätten nicht
   mehr vor, sind es am Ende ein paar weniger.
3. Mit *Foto*, *Vorlage* und *Ausgemalt* (oder ← →) vergleichen.
4. **Drucken** (Strg+P). Im Druckdialog ankreuzen:
   - Malvorlage mit Farbliste (eine Seite)
   - Malvorlage blattfüllend, Farbliste extra (zwei Seiten; Querformate
     werden gedreht)
   - Ausgemaltes Bild als Muster
   - Farbfelder der Farbliste farbig drucken – sonst bleiben sie leer, um die
     eigenen Stifte auszuprobieren

Als Papier im Druckdialog A4 einstellen. *Optionen → Graue Linien und Zahlen*
druckt heller, dann verschwinden sie unter der Farbe.

## Grenzen

- JPG: bis 30000 Punkte je Seite; getestet mit 12 Megapixeln. „Progressiv“
  gespeicherte JPGs gehen nur bis etwa 8 Megapixel.
- PNG, GIF und WEBP liest die *Graphics Import Library* von FreeGEOS. Sie
  nimmt PNG nur bis etwa 1500 bis 2000 Punkte Breite. Größere als JPG speichern.
- Die Farbnamen sind die ähnlichsten aus einer Liste von 60.

## Schrift

Am Bildschirm erscheint alles in der Systemschrift von GEOS (normalerweise
Berkeley). Gedruckt wird mit URW Sans, weil eine Bitmap-Schrift auf dem Papier
stufig würde.

## Quelltext

| Datei | Inhalt |
|---|---|
| `malnz.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – hier anfangen |
| `mzfoto.goh` | Foto lesen und zu einem Raster verkleinern |
| `mzrech.goh` | Farben suchen, Flächen bilden, Platz für die Zahlen |
| `mzlinie.goh` | Umrisse als glatte Linien |
| `mzseite.goh` | Zeichnen, Farbliste, Bildschirm |
| `mzdruck.goh` | Druckseiten |
| `mzablauf.goh` | Ablauf, Farbnamen, Einstellungen |
| `JpegErr/` | Fehlerausgang der JPEG-Bibliothek (aus dem PDF-Viewer von FreeGEOS) |

## Bauen

```
copy MalenNachZahlen %LOCAL_ROOT%\Appl\MalenNachZahlen
cd %LOCAL_ROOT%\Appl\MalenNachZahlen
mkmf
pmake depend
pmake malnzec.geo
pmake malnz.geo
```

`pmake depend` meldet dabei `file "JpegErr", line 1: parse error`; das ist ohne
Folgen. Kennung `MALZ`, Hersteller-ID 16506.

Beispielfoto: Katze „Chelsea“ von Stéfan van der Walt (CC0).

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0

## Echte GeoWrite-Hilfe (25. Dezember 2026)

Aus `hilfe/malen-nach-zahlen.txt` wurde die compilierte Hilfedatei `fertig/MALNZH.000` („Malen nach Zahlen Hilfe“) erzeugt (mit `tools/hilfe.py`; Inhaltsverzeichnis mit blauen Pfeilen). Sie gehört nach `USERDATA\HELP`; F1 bzw. das Fragezeichen öffnet sie. Nur eine Sprachfassung mit demselben Langnamen darf dort liegen.
