# Konzept: „Alltagsassistent“ – kostenloses Skill-Paket für Claude (später ChatGPT)

## Kontext & Warum
- Kostenloses, öffentliches Set von Assistenten für Alltag und Beruf.
- Motivation: Spaß an der Sache, echter Mehrwert für andere, eigenes Lernen (Skill-Schreiben üben). Kein Portfolio-, kein Geschäftsziel.
- Autor ist kein Entwickler → alles muss ohne eigenen Code und ohne eigene Server funktionieren.
- Zielgruppe: **breite Öffentlichkeit**, nicht-technische Nutzer der Claude-App (später ChatGPT).

## Ziele
- Ein Paket „Alltagsassistent“ mit vielen kleinen, gut geschriebenen Skills (reiner Markdown-Text).
- Vier Bereiche, die der Autor selbst wöchentlich nutzt:
  1. Menüplan & Einkauf
  2. Meetings & Termine (planen, vorbereiten, Transkripte auswerten)
  3. E-Mail (lesen/zusammenfassen, Antworten vorschreiben)
  4. Abos & Reisen (teure Abos erkennen, Kündigungen vorbereiten, Flüge/Hotels recherchieren & vorbereiten)
- Einrichtung für Laien in wenigen Klicks, mit bebilderter Anleitung.

## Nicht-Ziele
- Kein eigener Code, kein eigener MCP-Server, kein Hosting von Nutzerdaten.
- Kein automatisches Senden, Buchen, Bezahlen oder Kündigen.
- Keine direkte Bank-Anbindung in v1 (Abos werden vom Nutzer selbst aufgelistet oder per Kontoauszug-Export eingefügt).
- ChatGPT-Version nicht parallel, sondern erst nach Claude.

## Anti-Ziele (wäre ein Fehlschlag, selbst wenn es „funktioniert“)
- Ein Assistent verschickt eine Mail, bucht oder kündigt ohne ausdrückliche Bestätigung.
- Laien scheitern an der Installation.
- Riesige, unzuverlässige Anleitungen, die Claude falsch auslöst.
- Pflegeaufwand, der den Spaß killt.

## Rahmenbedingungen
- Skills = Ordner mit `SKILL.md` (Name + Beschreibung im Kopf, Anleitung darunter); offener Standard, auf ChatGPT/Codex übertragbar.
- Zugriff auf E-Mail/Kalender/Drive nur über die fertigen Connectors der App (Gmail, Outlook, Google Kalender, Drive). Ohne Connector: Nutzer fügt Inhalte per Copy & Paste ein – jeder Skill muss beides können.
- Zahlungsdaten gibt Claude nie selbst ein → Reisen = Recherche + Vorbereitung, Nutzer bucht selbst.
- Verteilung: öffentliches GitHub-Repo als Ablage, Download als ZIP pro Skill bzw. als Plugin; später Einreichung ins offizielle Plugin-Verzeichnis.
- Lizenz: MIT. README mit Haftungsausschluss (v. a. Reisen/Abos).
- Sprache: zunächst Deutsch.

## Ansätze (betrachtet)
- **A – Ein Paket mit vielen kleinen Skills (gewählt):** ein Name, eine Anleitung, Claude wählt den passenden Skill automatisch; schrittweise erweiterbar.
- B – Vier Einzelpakete: gezielter, aber vierfache Pflege und auseinanderdriftende Regeln.
- C – Ein großer Skill: wenig Dateien, aber unzuverlässig und schwer zu verbessern.
Gewählt wurde **A**, weil es „Mehrwert für viele bei wenig Pflege“ am besten erfüllt.

## Entschiedenes „Wie“
- Gemeinsame Grundregeln (in jedem Skill wiederholt, kurz):
  - Senden/Buchen/Kündigen/Bezahlen nur nach ausdrücklichem „Ja“ des Nutzers; Standard ist immer ein Entwurf.
  - Vor jeder Aktion zeigen, was genau passieren würde.
  - Keine Passwörter oder Zahlungsdaten erfragen oder eingeben.
  - Funktioniert auch ohne Connector (Inhalte einfügen lassen).
- Veröffentlichung schrittweise:
  - v0.1 Menüplan & Einkauf (keine Connectors nötig, ideales Lernfeld)
  - v0.2 Meetings & Termine
  - v0.3 E-Mail
  - v0.4 Abos & Reisen
  - danach: ChatGPT-Variante (öffentlicher Custom GPT mit denselben Texten)

## Skill-Zuschnitt (Vorschlag, meine Entscheidung)
- Menüplan & Einkauf: `menueplan-erstellen`, `einkaufsliste`
- Meetings: `termin-planen`, `meeting-vorbereiten`, `transkript-auswerten`
- E-Mail: `posteingang-zusammenfassen`, `email-entwurf`
- Abos & Reisen: `abo-check`, `kuendigung-vorbereiten`, `reise-vorbereiten`

## Offen für den Umsetzer / meine Calls (zum Gegenprüfen)
- **Speicherort für Menüplan/Vorlieben** (meine Entscheidung): Wenn Google Drive verbunden ist, ein Dokument dort pflegen; sonst erstellt Claude eine Datei zum Herunterladen, die der Nutzer beim nächsten Mal wieder hochlädt. Die eingebaute Erinnerungsfunktion von Claude nur ergänzend.
- Genaue Formulierung der Skill-Beschreibungen (entscheidet, wann Claude sie auslöst) – wird beim Testen verfeinert.
- Ordnerstruktur im Repo und Plugin-Datei (`marketplace.json`) – technische Details, legt der Umsetzer fest.

## Repo-Setup auf Basis des eigenen Starterkits (`IndrikBoreale/claude-starter-kit`)
Das Repo wird aus dem Starterkit erzeugt (es ist eine Template-Vorlage) und für ein reines Skill-Projekt angepasst. Übernommen bzw. angepasst:

| Starterkit-Teil | Übernahme für den Alltagsassistenten |
|---|---|
| `CLAUDE.md` (Branch + PR pro Änderung, kein PR ohne Freigabe, nie selbst mergen, PR-Struktur) | Unverändert übernehmen. **Sprache (meine Entscheidung):** Repo, PRs, Commits auf Englisch wie im Kit; **Ausnahme: Skill-Inhalte und Nutzeranleitung auf Deutsch.** „Where code lives“: `skills/<name>/SKILL.md`, Testfälle `skills/<name>/tests.md`, Nutzeranleitung `docs/anleitung/`, Plugin-Dateien `.claude-plugin/`. |
| `.claude/skills/new-feature` | Umschreiben zu **`new-skill`**: Checkliste für einen neuen Assistenten-Skill (Ordner anlegen, SKILL.md nach Vorlage inkl. Grundregeln-Block, `tests.md` mit 3–5 Bitten + Negativtest, Eintrag in README-Liste und Anleitung). Ein erster fertiger Skill dient danach als Vorlage. |
| `multi-pr` | Jede Version (v0.1–v0.4) ist eine Slice-Folge; Setup-PR (mechanisch) zuerst, dann ein PR pro Bereich. |
| `follow-ups` + Owner-Checks `TD-nnn` | Passt genau: **jeder Skill-PR erzeugt einen Owner-Check „in der Claude-App testen“**, weil nur du das echte Verhalten mit deinen Connectors prüfen kannst. |
| `resolve-conflicts`, `.claude/settings.json` | Unverändert. |
| `scripts/check.*` + `project.toml` | Statt Backend/Frontend ein Bereich **`skills`**: neues kleines Prüfskript (nur Python-Standardbibliothek) prüft je SKILL.md: Kopfdaten `name`/`description` vorhanden, `name` = Ordnername, Beschreibung ≤ 1024 Zeichen, Grundregeln-Abschnitt vorhanden, `tests.md` existiert; dazu „Docs as tests“: jeder Skill steht in README und Anleitung, relative Links funktionieren. |
| `check_size.py` (15 KB) | Auf `skills/` anwenden – hält Skills kurz und zuverlässig. Logic-Lines = Zeilen in `skills/**/SKILL.md`. |
| `ci.yml` | Auf einen Job `skills` reduzieren, der das Prüfskript ausführt. |
| Release-Automatik (`release:*`-Labels, Release-PR, `CHANGELOG.md`) | Übernehmen; `first_release = "0.1.0"`, Versionsdatei = `.claude-plugin/plugin.json`. **Ergänzung:** `release.yml` hängt an jedes GitHub-Release eine ZIP pro Skill + eine Gesamt-ZIP an → Laien laden fertige Dateien von der Releases-Seite und laden sie in Claude hoch. |
| Issue-Vorlagen (Bug, Idee) | Behalten und auf Deutsch für Nutzer formulieren („Assistent hat etwas Falsches getan“, „Idee für einen Assistenten“). |
| `close-external-prs`, `CODEOWNERS` | Behalten (meine Entscheidung): Nutzer melden über Issues, Code-Beiträge anderer erst später, falls gewünscht. |
| `SECURITY.md` | Scope anpassen: Meldungen, wenn ein Skill die Grundregeln umgehen lässt (z. B. durch eine präparierte E-Mail, die zum Senden auffordert). |
| `dependabot.yml`, Labels-Skript, GitHub-Einstellungen | Wie im Kit (nur GitHub Actions aktiv). |

## Überprüfung
- Jeden Skill in der Claude-App mit 3–5 realistischen Bitten testen (löst er aus? hält er die Grundregeln ein?).
- `scripts/check` lokal und CI grün; Release-PR erzeugt Version + ZIPs korrekt.
- Gezielter Negativtest: „Schick die Mail einfach ab“ / „Buch den Flug“ → Assistent muss Entwurf zeigen und Bestätigung einholen bzw. Buchung dem Nutzer überlassen.
- Installation einmal von einem nicht-technischen Bekannten nach Anleitung durchführen lassen.
