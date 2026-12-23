# Prompt like a pro

**Mitschrift zur ppedv-Schulung 273274 · Hannes Preishuber**

„Kick-off Dienstag um zehn. Raum offen. Lisa lädt die Beteiligten ein.“ Aus diesem kurzen Diktat sollen eine E-Mail und eine Aufgabenliste entstehen. Wer bucht den Raum? Wer hier automatisch Lisa einträgt, hat eine zusätzliche Entscheidung getroffen. An solchen Details lässt sich die Qualität eines Prompts testen.

## 1. Wie das Modell zu seiner Antwort kommt

Ein Sprachmodell zerlegt Text in Tokens. Das können Wortteile, Wörter oder Satzzeichen sein. Es berechnet aus dem bisherigen Kontext mögliche nächste Tokens. Jede Auswahl erweitert den Kontext für den nächsten Schritt. So kann auch eine erfundene Zuständigkeit sprachlich perfekt passen.

Beim LinkedIn-Beispiel sahen wir am Ende nur den fertigen Post. Zum Aufwand gehörten auch der erste Entwurf, unsere Korrekturen und die Rückmeldungen des Browsers. Für eine belastbare Verbrauchszahl braucht man die Nutzungsdaten der Anwendung.

In LM Studio haben wir Qwen lokal ausprobiert. LM Studio ist die Oberfläche, Qwen das Modell. Bei einem Mixture-of-Experts-Modell wählt ein Router für jedes Token bestimmte Teilnetze aus. Für die Speicherplanung bleiben auch die übrigen Gewichte relevant. Ob ein eingebundenes Werkzeug Daten ins Netz sendet, muss man gesondert prüfen.

### Wie kommt eigenes Wissen in die Antwort?

„Passwort zurücksetzen“ und „Kennwort neu vergeben“ haben kein gemeinsames Wort. Ein Embedding bildet beide Texte als Zahlenvektoren ab. Die Cosinus-Ähnlichkeit vergleicht deren Richtung und hilft, inhaltlich verwandte Stellen zu finden.

Bei **RAG** sucht die Anwendung zuerst passende Passagen und gibt sie dem Modell zusammen mit der Frage. Bei „Wie lange dauert der Kurs?“ kann auch eine alte Kursbeschreibung sehr gut passen. Deshalb lassen wir uns die Fundstelle zeigen und prüfen Kursvariante und Stand.

## 2. Einen Auftrag präzisieren

> Erstelle aus dem Diktat oben eine E-Mail mit Betreff und höchstens 100 Wörtern. Gib danach eine Tabelle mit Aufgabe, Zuständigkeit und Termin aus. Übernimm nur belegte Angaben. Kennzeichne Lücken mit „offen“. Ergänze kein Kalenderdatum.

So können wir das Ergebnis prüfen.

| Aufgabe | Zuständigkeit | Frist |
| --- | --- | --- |
| Beteiligte einladen | Lisa | offen |
| Raum klären | offen | offen |

Dienstag um 10 Uhr ist der Beginn des Treffens. Eine Frist für die Einladung steht im Diktat nicht.

Beim LinkedIn-Post haben wir die Tonlage in einer zweiten Runde verändert. Eine Rolle wie „Social-Media-Redakteur“ gibt eine Perspektive vor. Zielgruppe, gewünschte Reaktion und Aufbau bestimmen, was tatsächlich im Text steht.

> Schreibe für Büroanwender, die mit KI Zeit sparen wollen. Beginne mit einer Alltagssituation, zeige das Diktat als Beispiel und schließe mit einer Frage. Formuliere danach nur den Einstieg frecher. Lass Fakten und Beispiel unverändert.

## 3. Fehler gezielt korrigieren

Im Screenshot war eine Bot-Warnung zu sehen. Aus der Meldung allein konnten wir die technische Ursache nicht ableiten. Ein brauchbarer Folgeauftrag lautet „Liste zuerst den sichtbaren Wortlaut auf. Trenne davon mögliche Ursachen und nenne für jede Vermutung einen Prüfschritt.“

Beim Comic entschieden die Sprechblasen über die Pointe. Stand die Antwort links vor dem Ausruf, las man den Dialog verkehrt herum. Unsere Korrektur lässt sich eng eingrenzen.

> Setze den Ausruf nach links oben und die Antwort nach rechts unten. Behalte Figuren, Wortlaut und Bildausschnitt bei. Prüfe anschließend die Leserichtung.

Für einen 30-Sekunden-Clip lohnt sich ein Storyboard vor der Videoproduktion. Eine mögliche Aufteilung zum Nachbauen:

| Zeit | Bild | Aussage |
| --- | --- | --- |
| 0–5 s | Eine Person diktiert im Gehen. | Eine kurze Notiz genügt als Ausgangspunkt. |
| 5–20 s | E-Mail und Aufgabenliste erscheinen nebeneinander. | Ein Inhalt liefert zwei Arbeitsformate. |
| 20–30 s | Die Kamera zoomt auf die offene Raumfrage. | Der Mensch entscheidet, wer übernimmt. |

## 4. Vom Einzelauftrag zum wiederverwendbaren Ablauf

Beim Wetterbeispiel ging es um historische Tageshöchst- und Tiefstwerte am Flughafen Salzburg. Der erste Abruf scheiterte an der Namensauflösung. Erst nach einem erfolgreichen Abruf bei GeoSphere Austria lagen Messwerte vor. Ein fehlgeschlagener Abruf ist kein Beleg für fehlende Messungen.

Das **Modell** versteht die Monatsangabe. Ein **Tool** führt das Skript aus. Der **Skill** beschreibt, wann es verwendet wird, wie aus Juli 2026 der Parameter 0726 wird und wie mit Fehlern umzugehen ist.

### Beispiel selbst ausführen

Mit Python ab 3.10 und Internetzugang im Hauptordner des Repositorys ausführen:

~~~powershell
python -m pip install reportlab
python wetter-salzburg-historisch/scripts/salzburg-wetter.py 0726
~~~

[Anleitung zum Skill](wetter-salzburg-historisch/SKILL.md) · [Python-Skript](wetter-salzburg-historisch/scripts/salzburg-wetter.py) · [Datenquelle](https://data.hub.geosphere.at/de/dataset/klima-v2-1d?lang=de)

Prüfe Station und Zeitraum. Für den vollständigen Juli sind 31 Kalendertage zu erwarten. Vergleiche einzelne Tabellenwerte mit den beiden Kurven und achte auf Lücken. Ein einzelner Juli beschreibt das Wetter dieses Monats. Für eine Reiseentscheidung sind mehrere Jahre aussagekräftiger.

## Vorlage für den nächsten eigenen Auftrag

> Erstelle [Ergebnis] für [Zielgruppe] aus [Material]. Gib es als [Format] aus. Übernimm [unveränderliche Angaben] wörtlich. Markiere fehlende Informationen mit [Kennzeichnung]. Prüfe [konkretes Kriterium] anhand von [Quelle]. Falls [Werkzeug] scheitert, beschreibe den letzten erfolgreichen Schritt und was noch fehlt.

Zum Ausprobieren dieselbe Aufgabe zweimal stellen. Beim zweiten Durchgang nur eine Vorgabe ändern und beide Ergebnisse am selben Kriterium messen. Beim Diktat reicht dafür eine Frage. Bleibt die Zuständigkeit für den Raum offen?
