---
name: wetter-salzburg-historisch
description: Ruft historische Tageshöchst- und Tiefsttemperaturen für Salzburg-Flughafen ab und erstellt ein PDF mit Temperaturdiagramm und Datentabelle. Verwenden bei Monatsabfragen für diese Station, etwa 0926 für September 2026.
---

# Historisches Wetter am Flughafen Salzburg

Übernimm den gewünschten Monat als vierstelligen Parameter `MMJJ`. Zum Beispiel wird September 2026 zu `0926`. Wenn nur der Monatsname angegeben ist, verwende das aktuelle Jahr und nenne diese Annahme. Der laufende Monat reicht bis zum letzten abgeschlossenen Tag.

Führe aus dem gewünschten Ausgabeordner das gebündelte [Python-Skript](scripts/salzburg-wetter.py) aus:

```powershell
python "<absoluter Pfad zum Skill>/scripts/salzburg-wetter.py" 0926
```

Das Skript braucht Python ab 3.10, `reportlab` und Zugriff auf die GeoSphere-Austria-API. Falls der Standardinterpreter fehlt, verwende den verfügbaren gebündelten Interpreter mit `reportlab`.

Das PDF heißt `salzburg-flughafen-JJJJ-MM.pdf`. Verlinke es nach erfolgreicher Erzeugung. Wenn der Abruf fehlschlägt, nenne den konkreten Fehler. Verwende für Flughafenmesswerte keine Stadtvorhersagen und gib ein bereits vorhandenes PDF nur dann als Ergebnis aus, wenn es zum aktuellen Auftrag passt und seine Herkunft geklärt ist.
