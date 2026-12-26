# MacAir Control installieren

Zuerst die Mac-Automatik wiederherstellen und die alte App schließen. MacAir-Control-5.3.deb doppelt anklicken. Alternativ im Downloadordner `sudo apt install ./MacAir-Control-5.3.deb` ausführen. MacAir Control im Menü starten.

Intel-Modelle von 2018, 2019 und 2020 unterstützen einen Lüfter mit passendem macsmc-Treiber und CPU-Sensor. Auf Apple Silicon werden nur verfügbare CPU- oder SoC-Messwerte angezeigt. Das Symbol im Panel hängt von der Desktop-Umgebung ab.

Die Temperaturregelung fordert bei 85 °C volle Drehzahl an und gibt bei 75 °C die Kontrolle zurück. Bei Verwendung des Schiebereglers läuft der Lüfter ab 80 °C für den Rest der fünf Minuten mit maximaler Zieldrehzahl. Die App lehnt niedrigere Startwerte als die aktuelle Drehzahl oder den Zielwert ab. Der Autostart öffnet nur das Fenster.

Nur eine Lüftersteuerung gleichzeitig verwenden. Vor Ruhezustand und Beenden die Mac-Automatik wiederherstellen. Bei Fehler erneut versuchen und dann neu starten. Bei anhaltend fast 100 °C im Leerlauf ausschalten und die Kühlung prüfen lassen. Turbo Boost wird separat gesteuert.

Zur Deinstallation Autostart deaktivieren, Automatik und frühere Turbo-Einstellung wiederherstellen, App schließen und `sudo apt remove macair-temperatur` ausführen.

Der Projektinhaber hat Version 5.1 auf einem Intel MacBook Air von 2019 getestet. Temperaturanzeige, manuelle und temperaturabhängige Lüftersteuerung, Turbo Boost und Temperaturdiagramm funktionierten auf diesem Gerät.

## Neu in 5.3

Bei deaktivierter Steuerung **Lüftersteuerung aktivieren** wählen und bis zum Neustart freigeben. Grün bedeutet bereit. MAX fordert die jeweilige Höchstdrehzahl an. Boost zeigt die Restzeit für 5, 15 oder 30 Minuten an. Zur vorzeitigen Beendigung die Mac-Automatik wiederherstellen.

Die Steuerung von einem oder zwei Lüftern auf älteren Intel MacBooks mit applesmc ist experimentell und nur in Simulationen getestet.

## Updates ab Version 5.2

Die installierte App fragt GitHub etwa einmal täglich nach stabilen Versionen. GitHub erhält die IP-Adresse, aber keine Messwerte. Unter Updates kann man die tägliche Suche ausschalten oder manuell suchen. Vor dem Download die Lüfterautomatik wiederherstellen. Nach der Prüfung das Öffnen des Installationsprogramms bestätigen, dort die Installation genehmigen und die App erneut öffnen. Die portable Ausgabe sucht nicht nach Updates.
