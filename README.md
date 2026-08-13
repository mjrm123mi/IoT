# IoT Project


1. Projektübersicht
Dieses Projekt realisiert eine Ende-zu-Ende IoT-Lösung zur Raumklimaüberwachung und automatisierten Steuerung. 
Das System erfasst Temperatur und Feuchtigkeit und visualisiert diese in Echtzeit. 
Bei Schwellenwertüberschreitungen wird ein Ventilator aktiviert.


2. Systemarchitektur
   Das System folgt der klassischen 3-Schicht-IoT-Architektur:

Constrained Device Layer: Ein ESP32 fungiert als Mikrocontroller. 
Er liest Daten eines DHT22-Sensors ein und steuert einen Ventilator als Aktor.
Gateway Layer: Ein Raspberry Pi dient als Brücke zum Backend. 
Hier läuft die Orchestrierung der Datenströme.
Backend/Cloud Layer: Speicherung in der InfluxDB (Zeitreihendatenbank) und Visualisierung über ein Grafana-Dashboard