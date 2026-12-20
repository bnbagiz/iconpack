# iconpack

Eigenes Icon-Pack (Anycons-Linienstil) für Android-Launcher wie Niagara.
120 Icons, jeweils schwarz und weiß:

| Ordner | Inhalt |
|---|---|
| `icons/sport` | Nobi (Training) |
| `icons/parfum` | Hana (Parfüm) |
| `icons/wohnen` | Wohnen · Sumi (Einrichtung, Grundriss, Möbel) |
| `icons/ausgaben` | Ausgaben-App (Finanz-Tracking) |
| `icons/kura` | Kura (alles speichern: Rezepte, Orte, Medien, Wunschliste) |
| `icons/sammlung` | Sammelordner für alle Apps |

## So funktioniert es

1. Die Quellen sind einfache SVGs in `icons/<app>/NN_name.svg` (24×24, nur Linien, Strichstärke und Größe setzt der Build: 67 % Skalierung, Linie ~0,8, wie bei Anycons; Werte `SCALE` und `STROKE_WIDTH` in `tools/build_pack.py`).
2. Bei jedem Push auf `main` startet die GitHub Action (`.github/workflows/build.yml`):
   `tools/build_pack.py` wandelt die SVGs in Android-Vector-Drawables um, Gradle baut die signierte APK, und sie wird als **Release** (`iconpack.apk`) veröffentlicht.
3. Auf dem Handy holt **Obtainium** die neueste APK aus dem Release.

## Icon ändern oder hinzufügen

- SVG in `icons/<app>/` ändern oder neu anlegen (Dateiname: nur `a-z`, `0-9`, `_`, mit Nummer vorn).
- Committen und pushen. Nach einigen Minuten liegt das neue Release da.
- Vorschau aller Motive: `python3 tools/make_review.py` erzeugt `tools/konzept-review.html` (im Browser öffnen). Neue Ordner zusätzlich in `APPS` in `tools/build_pack.py` eintragen.

## Einmalige Einrichtung

- Repo → Settings → Secrets and variables → Actions → zwei Repository-Secrets: `KEYSTORE_BASE64` und `KEYSTORE_PASSWORD` (Signaturschlüssel; muss für alle Updates derselbe bleiben).
- Handy: Obtainium installieren → „App hinzufügen" → `https://github.com/bnbagiz/iconpack`.
- Niagara: App lange drücken → Bearbeiten → Icon-Pack „Icon Pack" wählen.

## Lokal testen

```
python3 tools/build_pack.py   # erzeugt res/drawable usw. (nicht eingecheckt)
```
Die APK selbst baut die GitHub Action (Android-SDK nötig).
