# MacAir Control installieren

Zuerst die Mac-Automatik wiederherstellen und die alte App schließen. ZIP entpacken und MacAir-Control-5.1.deb doppelt anklicken. Alternativ im entpackten Ordner `sudo apt install ./MacAir-Control-5.1.deb` ausführen. MacAir Control im Menü starten.

Intel-Modelle von 2018, 2019 und 2020 unterstützen einen Lüfter mit passendem macsmc-Treiber und CPU-Sensor. Auf Apple Silicon werden nur verfügbare CPU- oder SoC-Messwerte angezeigt. Das Symbol im Panel hängt von der Desktop-Umgebung ab.

Die Temperaturregelung fordert bei 85 °C volle Drehzahl an und gibt bei 75 °C die Kontrolle zurück. Im manuellen Modus läuft der Lüfter ab 80 °C für den Rest der fünf Minuten mit maximaler Zieldrehzahl. Die App lehnt niedrigere Startwerte als die aktuelle Drehzahl oder den Zielwert ab. Der Autostart öffnet nur das Fenster.

Nur eine Lüftersteuerung gleichzeitig verwenden. Vor Ruhezustand und Beenden die Mac-Automatik wiederherstellen. Bei Fehler erneut versuchen und dann neu starten. Bei anhaltend fast 100 °C im Leerlauf ausschalten und die Kühlung prüfen lassen. Turbo Boost wird separat gesteuert.

Zur Deinstallation Autostart deaktivieren, Automatik und frühere Turbo-Einstellung wiederherstellen, App schließen und `sudo apt remove macair-temperatur` ausführen.

Der Projektinhaber hat Version 5.1 auf einem Intel MacBook Air von 2019 getestet. Temperaturanzeige, manuelle und temperaturabhängige Lüftersteuerung, Turbo Boost und Temperaturdiagramm funktionierten auf diesem Gerät.
