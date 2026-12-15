# Testplan

## parse_time
1. Zwei Zahlen, getrennt durch genau einen `:`
2. Führende Nullen optional (`"9:5"` ist ok)
3. Stunde 0–23
4. Minute 0–59
5. Sonst → `ValueError`

## parse_measurement
1. Kein String → `ValueError`
2. Genau 3 Felder, getrennt durch `;`
3. Leerzeichen um die Felder werden entfernt
4. Stadt darf nicht leer sein
5. Uhrzeit nach `parse_time`-Regeln
6. Temperatur wird mit `float(...)` umgewandelt
7. Keine Zahl → `ValueError`
8. Temperatur wird nicht auf Plausibilität geprüft (auch `999` ist ok)

## filter_by_temperature
1. Grenzen zählen mit (`lower <= temp <= upper`)
2. Reihenfolge bleibt
3. Doppelte Messungen bleiben doppelt
4. Eingabeliste wird nicht verändert
5. `lower > upper` → `ValueError`
6. Ergebnis ist eine neue Liste

## average_temperature
1. Nur Messungen mit exakt passendem Stadtnamen
2. Groß-/Kleinschreibung zählt
3. Mittelwert über alle passenden Messungen
4. Keine passende Messung → `ValueError`
5. Eingabe wird nicht verändert

## hottest_measurement
1. Gibt die Messung mit der höchsten Temperatur zurück
2. Gleichstand → die mit der frühesten Uhrzeit
3. Auch gleiche Uhrzeit → die, die zuerst in der Liste steht
4. Leere Liste → `ValueError`
5. Eingabe wird nicht verändert