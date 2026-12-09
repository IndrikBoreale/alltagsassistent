# Alltagsassistent

Der Alltagsassistent ist eine kostenlose Sammlung von Assistenten für die Claude-App, die dir beim Alltag helfen: Essen planen, einkaufen, Papierkram verstehen und mehr. Du schreibst ganz normal mit Claude, die Assistenten übernehmen die Fleißarbeit. Nichts wird ohne dein „Ja“ gesendet, gebucht oder bezahlt.

## Assistenten

- `menueplan-erstellen` – plant dein Essen für eine Woche als Tabelle und merkt sich deine Vorlieben. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md).
- `einkaufsliste` – macht aus deinem Essensplan eine Einkaufsliste nach Supermarkt-Abteilungen und zieht ab, was du schon da hast. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md).
- `brief-erklaeren` – erklärt Briefe von Amt, Versicherung oder Vermieter in einfacher Sprache, findet Fristen und entwirft eine Antwort. Siehe [Anleitung](docs/anleitung/brief-erklaeren.md).
- `abos-und-vertraege` – sammelt deine Abos und Verträge in einer Tabelle mit Kosten und Kündigungsterminen, zeigt Sparmöglichkeiten und entwirft Kündigungen. Siehe [Anleitung](docs/anleitung/abos-und-vertraege.md).

Weitere folgen: Einstieg in die KI, Resteküche, Reisen und Familienkalender.

## Installation in 3 Schritten

1. ZIP-Datei des Assistenten von der [Releases-Seite](https://github.com/IndrikBoreale/alltagsassistent/releases/latest) herunterladen. Nimm die ZIP-Datei, die nach dem Assistenten benannt ist (z. B. `menueplan-erstellen`), nicht die Sammel-ZIP.
2. In Claude unter Einstellungen den Skill hochladen. Falls nötig, schalte dort „Codeausführung und Dateierstellung“ ein.
3. Ausprobieren.

Die ausführliche Anleitung mit allen Details steht in [docs/anleitung/installation.md](docs/anleitung/installation.md).

## Datenschutz

Der Alltagsassistent hat keinen eigenen Server. Deine Daten bleiben zwischen dir, Claude und den Diensten, die du selbst mit Claude verbindest (zum Beispiel Google Drive). Das Projekt selbst sammelt und speichert nichts. Für Claude selbst gelten die Datenschutzbestimmungen von Anthropic.

## Haftungsausschluss

Der Alltagsassistent wird ohne jede Gewähr bereitgestellt. Prüfe jeden Entwurf, jede Buchung und jede Kündigung selbst, bevor du sie bestätigst. Lizenz: [MIT](LICENSE).

---

## For contributors (English)

This repository follows the starter-kit rules in [CLAUDE.md](CLAUDE.md). Run the local checks with `python scripts/check.py`. Add new skills with the `new-skill` skill and [docs/skill-vorlage.md](docs/skill-vorlage.md). Releases are described in [docs/releasing.md](docs/releasing.md). The English skill set (`en/`, plugin `everyday-assistant`) is described in [docs/features/multilingual.md](docs/features/multilingual.md). See also [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
