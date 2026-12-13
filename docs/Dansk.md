# Kom i gang med MacAir Control

Vælg først automatisk køling i den gamle app og luk den. Pak ZIP-filen ud. Dobbeltklik på MacAir-Control-5.1.deb og vælg Installer eller Opgrader. Find MacAir Control i menuen. Hvis installationen driller, kan du åbne en terminal i den udpakkede mappe og køre `sudo apt install ./MacAir-Control-5.1.deb`.

1. Se temperaturen og omdrejningerne, før du ændrer noget. Grafen viser de seneste to minutter.
2. Vælg Temperaturstyring for fuld fart ved 85 °C og Mac’ens automatik ved 75 °C. Login åbner kun appen.
3. Manuel styring varer højst fem minutter. Ved 80 °C bruges fuld fart resten af perioden. Appen afviser at starte med et lavere mål end det aktuelle omdrejningstal eller mål.
4. Vælg Tilbage til Mac’ens automatik inden dvale eller lukning. Ved fejl skal du prøve igen og derefter genstarte. Turbo Boost styres separat. Ved vedvarende temperatur tæt på 100 °C i tomgang skal du slukke og få kølingen tjekket.

Brug kun én blæserapp ad gangen. Intel-modeller fra 2018, 2019 og 2020 kan styre én blæser med kompatibel macsmc-driver og CPU-sensor. På Apple Silicon viser appen kun tilgængelige CPU- eller SoC-målinger. Version 5 er en prøveudgave. Panelikonet afhænger af skrivebordet.

Slå Åbn ved login fra, gendan automatik og tidligere Turbo-valg, luk appen og fjern med `sudo apt remove macair-temperatur`.

På en MacBook Air fra 2019 med Intel-processor har projektets ejer testet temperaturmåling, manuel og temperaturstyret blæserregulering, Turbo Boost og temperaturgraf i version 5.1. Alle fem funktioner virkede på den testede maskine.
