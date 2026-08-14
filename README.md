# IoT Project

1. **Projektübersicht**
Dieses Projekt realisiert eine Ende-zu-Ende IoT-Lösung zur Medikamentenkühlung.
Das System erfasst Temperatur und Feuchtigkeit und visualisiert diese in Echtzeit. 
Bei Schwellenwertüberschreitungen wird ein Lüfter aktiviert und eine Nachricht versendet.


2. **Systemarchitektur**
Das System folgt der klassischen 3-Schicht-IoT-Architektur:
Constrained Device Layer: Ein ESP32 fungiert als Mikrocontroller. 
Er liest Daten eines DHT22-Sensors ein und steuert einen Lüfter.
Gateway Layer: Ein Raspberry Pi dient als Brücke zum Backend. 
Hier läuft die Orchestrierung der Datenströme.
Backend/Cloud Layer: Speicherung in der InfluxDB (Zeitreihendatenbank) 
und Visualisierung über ein Grafana-Dashboard.
<br> <br>
3. **Implementierungsphasen**<br> <br>
Phase 1: Klima-Monitoring (Basislösung) Sensor: DHT22 an Pin D4.
Kommunikation: Übertragung der Werte (Temperatur, Luftfeuchtigkeit) alle 5 Sekunden via MQTT an den Broker (broker.f4.htw-berlin.de).
Format: JSON-Payload zur einfachen Verarbeitung im Backend.
<br> <br>
Phase 2: Edge Intelligence (Lüfter-Steuerung)
Wenn die Temperatur ≥ 27 °C erreicht, wird der Lüfter (an Pin 16 via Relais) aktiviert & eine Warnung pro Stunde gesendet.
Bei 28 Grad wird eine kritische Warnung per Node RED über Telegram alle 5 min gesendet.
<br> <br>
Phase 3: Telegram Bot (Erweiterung)
Ziel: Benachrichtigung der Nutzer:in direkt auf das Smartphone.
Technologie: Integration eines Telegram-Nodes in Node-RED.
<br> <br>
4. **Hardware**
ESP32, DHT22, 5V Fan, Relais, Rasberry Pi
<br> <br>
5. **Software**
MicroPython, MQTT, Node-RED, InfluxDB
<br> <br>
6. **Team:**
Eileen Al-Rubaiee, Maryam Mirza, Vivian Glaubig