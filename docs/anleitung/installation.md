# Installation

Zurück zur [Startseite](../../README.md). Danach geht es weiter mit der Anleitung zu [Menüplan und Einkauf](menueplan-und-einkauf.md).

<!-- Screenshots, die der Owner noch ergänzen muss (je einer pro Schritt):
1. Releases-Seite mit der Liste der ZIP-Dateien.
2. Eine heruntergeladene ZIP-Datei (Dateiname sichtbar).
3. Claude: Einstellungen -> Fähigkeiten -> Skills -> Skill hochladen.
4. Claude: Chat mit dem Beispielsatz und der Antwort des Assistenten.
5. Optional: Einstellungen -> Connectors mit Google Drive.
-->

## A) In der Claude-App (claude.ai oder Desktop-App)

1. Öffne die Releases-Seite: [github.com/IndrikBoreale/alltagsassistent/releases/latest](https://github.com/IndrikBoreale/alltagsassistent/releases/latest)
2. Lade die ZIP-Datei des gewünschten Assistenten herunter. Es gibt pro Assistent eine Datei. Sie heißt `alltagsassistent-<assistent>-<version>.zip`, zum Beispiel `alltagsassistent-menueplan-erstellen-0.1.0.zip`. Lade jeden Assistenten, den du nutzen willst, einzeln herunter und lade ihn einzeln in Claude hoch (ein Upload pro Assistent). Die Datei `alltagsassistent-<version>.zip` ohne Assistentennamen ist nur eine Sammlung aller Assistenten zum Herunterladen und Entpacken. Lade sie nicht in der Claude-App hoch.
3. Öffne in Claude die **Einstellungen**, dann **Fähigkeiten** (Capabilities), dann **Skills** und wähle **Skill hochladen**. Wähle die ZIP-Datei aus. Falls Claude danach fragt, schalte **Codeausführung und Dateierstellung** ein. Die Menünamen können etwas anders heißen, je nach Version der App.
4. Teste den Assistenten in einem neuen Chat, zum Beispiel mit: „Mach mir einen Menüplan für diese Woche.“

Optional: Verbinde Google Drive unter **Einstellungen**, dann **Connectors**. Dann kann der Assistent deine Pläne nach deiner Zustimmung in einem Dokument speichern und pflegen.

## B) Für Claude Code (für Technikinteressierte)

Tippe nacheinander diese beiden Befehle in den Claude-Code-Chat:

```
/plugin marketplace add IndrikBoreale/alltagsassistent
/plugin install alltagsassistent@alltagsassistent
```
