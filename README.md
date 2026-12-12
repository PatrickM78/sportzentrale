# Sportzentrale

Persönliche Sportübersicht (1. FC Köln, Fußball, Motorsport, Darts, Heute & TV) als statische Seite auf GitHub Pages.

- Komplett kostenlos: öffentliches Repository, GitHub Pages, GitHub Actions. Keine API-Schlüssel, keine Konten bei Datenanbietern.
- Die Seite holt beim Öffnen, alle 2–3 Minuten (solange sichtbar) und per ⟳-Knopf frische Daten direkt bei OpenLigaDB und ESPN.
- Die Action `Daten aktualisieren` legt alle 30 Minuten Grunddaten in `data/base.json` ab (inkl. MotoGP, das der Browser nicht direkt abrufen darf).
- Fällt eine Quelle aus oder wird kostenpflichtig, öffnet sich der betroffene Bereich nicht, der Rest läuft weiter.

Quellen: OpenLigaDB, Jolpica-F1, motogp.com, ESPN (Aufstellungen), Wikipedia (Darts-Finals bis 2025), netzwelt.de (TV-Rechte, Stand Dez. 2026).
