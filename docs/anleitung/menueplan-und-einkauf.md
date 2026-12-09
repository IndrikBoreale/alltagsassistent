# Menüplan und Einkauf

Noch nicht installiert? Siehe die [Installation](installation.md).

## Menüplan erstellen

Der Assistent `menueplan-erstellen` plant dein Essen für eine Woche. Du bekommst eine Tabelle von Montag bis Sonntag mit Gericht, Kochzeit und einer kurzen Notiz. Kein Gericht kommt doppelt vor, und Reste werden, wo es passt, am nächsten Tag weiterverwendet.

Beim ersten Mal stellt er einmalig ein paar kurze Fragen: Personen, Ernährungsweise, Unverträglichkeiten, Kochzeit und Budget. Zu jeder Frage schlägt er einen Standard vor. Wenn der passt, schreib einfach „passt“.

### Was du schreiben kannst

- „Mach mir einen Menüplan für diese Woche.“
- „Was koche ich diese Woche? Wir sind zu viert und essen vegetarisch.“
- „Ändere bitte den Mittwoch, da habe ich keine Zeit zum Kochen.“

### Wo der Plan gespeichert wird

- **Mit Google Drive:** Ist Google Drive in Claude verbunden, legt der Assistent ein Dokument „Alltagsassistent – Menüplan“ an und pflegt es weiter. Bevor er etwas überschreibt, zeigt er dir die Änderung und fragt nach.
- **Ohne Google Drive:** Du bekommst den Plan als Datei zum Herunterladen (oder als Text zum Kopieren). Der Assistent speichert dann nichts. Lade die Datei beim nächsten Mal wieder hoch, dann macht er dort weiter und kennt deine Vorlieben schon.

Am Ende fragt der Assistent, ob er aus dem Plan eine Einkaufsliste machen soll.

## Einkaufsliste

Der Assistent `einkaufsliste` macht aus deinem Essensplan eine Einkaufsliste. Die Mengen werden auf deine Personenzahl gerechnet, gleiche Zutaten werden zusammengezählt, und die Liste ist nach Abteilungen im Supermarkt sortiert (Obst & Gemüse, Kühlregal und so weiter). Er fragt einmal, was du schon zu Hause hast, und zieht das ab. Wenn dir das zu viel ist, schreib „mach einfach“, dann bekommst du die volle Liste und hakst selbst ab.

Er bestellt nie etwas. Wenn du die Liste in einer Einkaufs-App brauchst, bekommst du sie als einfachen Text zum Kopieren und bestellst selbst.

### Was du schreiben kannst

- „Ja, mach daraus die Einkaufsliste.“
- „Was muss ich einkaufen? Ich koche drei Tage Pasta.“
- „Mach eine gemeinsame Einkaufsliste für diese und nächste Woche. Nudeln und Reis habe ich noch.“

### Wo die Liste gespeichert wird

- **Mit Google Drive:** Der Assistent legt ein Dokument „Alltagsassistent – Einkaufsliste“ an. Bevor er etwas überschreibt, zeigt er dir die Änderung und fragt nach.
- **Ohne Google Drive:** Du bekommst die Liste als Datei `einkaufsliste.md` zum Herunterladen (oder als Text zum Kopieren). Der Assistent speichert dann nichts.

## Resteküche

Der Assistent `restekueche` hilft, wenn noch Lebensmittel da sind und du nicht weißt, was du daraus kochen sollst. Schreib auf, was du hast, oder schick ein Foto von deinem Kühlschrank. Er schlägt dir zwei bis drei Gerichte vor und verbraucht dabei zuerst, was bald schlecht wird. Zu jedem Gericht steht, was es verbraucht und was dir noch fehlt (höchstens ein paar Kleinigkeiten). Such dir eins aus, dann bekommst du ein kurzes Rezept.

Salz, Pfeffer, Öl, Mehl, Zucker und Zwiebeln setzt er als vorhanden voraus. Hast du schon einen Menüplan, nutzt er die Vorlieben daraus (Personen, Ernährungsweise, Unverträglichkeiten), ohne neu zu fragen. Sonst fragt er kurz nach. Lebensmittel, bei denen du dir nicht sicher bist, ob sie noch gut sind, verplant er nicht.

Er bestellt nie etwas. Fehlt etwas, fragt er, ob er es auf deine Einkaufsliste setzen soll, oder gibt dir die fehlenden Zutaten als Text zum Kopieren.

### Was du schreiben kannst

- „Ich habe noch Zucchini, Reis und Feta. Was kann ich heute kochen?“
- „Was mache ich aus meinem Kühlschrank?“ (mit Foto)
- „Reste verwerten, aber bitte vegetarisch und in 20 Minuten.“

### Wo etwas gespeichert wird

Die Resteküche speichert nichts. Das Rezept steht im Chat; auf Wunsch bekommst du es als Datei `rezept.md` zum Herunterladen. Fehlende Zutaten landen nur nach deinem „Ja“ auf der Einkaufsliste.
