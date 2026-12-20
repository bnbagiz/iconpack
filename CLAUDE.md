# iconpack – Hinweise für Claude

- Patrick spricht Deutsch; Antworten, Kommentare und Commit-Texte auf Deutsch, kurz.
- Quellen der Wahrheit sind nur die SVGs in `icons/<app>/`. Android-Ressourcen (`res/drawable`, `res/xml`, `assets`, `values/icons.xml`) werden von `tools/build_pack.py` erzeugt und nicht eingecheckt.
- Stil (Anycons-artig): 24×24-Raster, nur Linien (kein `fill`), keine Strichstärke in der SVG (kommt aus dem Build: `STROKE_WIDTH` 1,2 und `SCALE` 0,67 in `tools/build_pack.py`, runde Enden; an den Anycons gemessen). Erlaubte Elemente: `path`, `circle`, `ellipse` (mit `rotate`), `rect`.
- Dateinamen: `NN_name.svg`, nur `a-z`, `0-9`, `_`. Jedes SVG ergibt `<ordner>_<name>_black` und `_white`.
- Nach Änderungen `python3 tools/build_pack.py` laufen lassen (prüft Namen und Elemente), dann pushen. Die APK baut GitHub Actions; hier gibt es kein Android-SDK.
- Release/Signatur: Secrets `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, Key-Alias `iconpack`. Den Schlüssel nie ändern, sonst lassen sich bestehende Installationen nicht aktualisieren.
- Ordner = Apps: `sport` (Nobi), `parfum` (Hana), `wohnen` (Sumi), `ausgaben`, `kura` (Kura), `sammlung` (Sammelordner für alle Apps). Neuer Ordner → in `APPS` in `tools/build_pack.py` eintragen.
- Vorschau: `python3 tools/make_review.py` (erzeugt `tools/konzept-review.html`).
- Push direkt auf `main` löst den Build aus.
