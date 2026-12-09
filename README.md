# Alltagsassistent

*English speakers: see [Everyday Assistant (English)](#english) below.*

Der Alltagsassistent ist eine kostenlose Sammlung von Assistenten für die Claude-App, die dir beim Alltag helfen: Essen planen, einkaufen, Papierkram verstehen und mehr. Du schreibst ganz normal mit Claude, die Assistenten übernehmen die Fleißarbeit. Nichts wird ohne dein „Ja“ gesendet, gebucht oder bezahlt.

## Assistenten

- `menueplan-erstellen` – plant dein Essen für eine Woche als Tabelle und merkt sich deine Vorlieben. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md).
- `einkaufsliste` – macht aus deinem Essensplan eine Einkaufsliste nach Supermarkt-Abteilungen und zieht ab, was du schon da hast. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md).
- `brief-erklaeren` – erklärt Briefe von Amt, Versicherung oder Vermieter in einfacher Sprache, findet Fristen und entwirft eine Antwort. Siehe [Anleitung](docs/anleitung/brief-erklaeren.md).
- `abos-und-vertraege` – sammelt deine Abos und Verträge in einer Tabelle mit Kosten und Kündigungsterminen, zeigt Sparmöglichkeiten und entwirft Kündigungen. Siehe [Anleitung](docs/anleitung/abos-und-vertraege.md).
- `ki-einstieg` – hilft dir beim Einstieg in die KI: fragt nach deinem Alltag, zeigt dir, wobei Claude helfen kann und wie du gute Fragen stellst. Siehe [Anleitung](docs/anleitung/ki-einstieg.md).
- `restekueche` – schlägt dir Gerichte aus dem vor, was du noch zu Hause hast, verbraucht zuerst, was bald schlecht wird, und gibt dir ein kurzes Rezept. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md#resteküche).
- `reise-planen` – plant deine Reise mit Tagesplan, Budgetschätzung und Packliste, ohne etwas zu buchen. Siehe [Anleitung](docs/anleitung/reise-planen.md).

Weitere folgen: Familienkalender.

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

<a id="english"></a>
## Everyday Assistant (English)

Everyday Assistant is the English edition: free assistants for the Claude app that take care of everyday chores. You chat with Claude as usual; the assistants do the legwork. Nothing is sent, booked or paid for without your "yes". Assistants that only make sense in Germany (explaining official German letters) are available in German only.

- `meal-plan` – plans your dinners for a week as a table and remembers your preferences. See the [guide](en/docs/guide/meal-plan-and-shopping.md).
- `shopping-list` – turns your meal plan into a shopping list sorted by store aisle and takes off what you already have. See the [guide](en/docs/guide/meal-plan-and-shopping.md).
- `leftovers` – suggests two or three dishes from what's left in your fridge (typed or as a photo) and gives you the recipe. See the [guide](en/docs/guide/meal-plan-and-shopping.md).
- `trip-planner` – plans a trip with a day-by-day itinerary, budget estimate and packing list; never books anything. See the [guide](en/docs/guide/trip-planner.md).
- `subscriptions` – lists your subscriptions and contracts with costs and cancel-by dates, shows ways to save and drafts cancellation letters. See the [guide](en/docs/guide/subscriptions.md).
- `ai-getting-started` – for people new to AI: what Claude can do in your everyday life, how to ask well, and where the limits are. See the [guide](en/docs/guide/ai-getting-started.md).

**Install in 3 steps:** download the assistant's ZIP file starting with `everyday-assistant-` from the [releases page](https://github.com/IndrikBoreale/alltagsassistent/releases/latest) (one file per assistant, not the collection ZIP), upload it in Claude under Settings, then try it. All details: [installation guide](en/docs/guide/installation.md).

The project has no server of its own and collects nothing; Anthropic's privacy policy applies to Claude itself. Provided without any warranty: check every draft before you confirm it. License: [MIT](LICENSE).

---

## For contributors (English)

This repository follows the starter-kit rules in [CLAUDE.md](CLAUDE.md). Run the local checks with `python scripts/check.py`. Add new skills with the `new-skill` skill and [docs/skill-vorlage.md](docs/skill-vorlage.md) (German) or [docs/skill-template.md](docs/skill-template.md) (English). Releases are described in [docs/releasing.md](docs/releasing.md). The English skill set (`en/`, plugin `everyday-assistant`) is described in [docs/features/multilingual.md](docs/features/multilingual.md). See also [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
