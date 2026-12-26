# Kom i gang med MacAir Control

Vælg først automatisk køling i den gamle app og luk den. Dobbeltklik på MacAir-Control-5.3.deb og vælg Installer eller Opgrader. Find MacAir Control i menuen. Hvis installationen driller, kan du åbne en terminal i downloadmappen og køre `sudo apt install ./MacAir-Control-5.3.deb`.

1. Se temperaturen og omdrejningerne, før du ændrer noget. Grafen viser de seneste to minutter.
2. Vælg Temperaturstyring for fuld fart ved 85 °C og Mac’ens automatik ved 75 °C. Login åbner kun appen.
3. Styring med skyderen varer højst fem minutter. Ved 80 °C bruges fuld fart resten af perioden. Appen afviser at starte med et lavere mål end det aktuelle omdrejningstal eller mål.
4. Vælg Tilbage til Mac’ens automatik inden dvale eller lukning. Ved fejl skal du prøve igen og derefter genstarte. Turbo Boost styres separat. Ved vedvarende temperatur tæt på 100 °C i tomgang skal du slukke og få kølingen tjekket.

Brug kun én blæserapp ad gangen. Intel-modeller fra 2018, 2019 og 2020 kan styre én blæser med kompatibel macsmc-driver og CPU-sensor. På Apple Silicon viser appen kun tilgængelige CPU- eller SoC-målinger. Panelikonet afhænger af skrivebordet.

Slå Åbn ved login fra, gendan automatik og tidligere Turbo-valg, luk appen og fjern med `sudo apt remove macair-temperatur`.

På en MacBook Air fra 2019 med Intel-processor har projektets ejer testet temperaturmåling, manuel og temperaturstyret blæserregulering, Turbo Boost og temperaturgraf i version 5.1. Alle fem funktioner virkede på den testede maskine.

## Nyheder i 5.3

Hvis driveren er slået fra, vælg **Aktivér blæserstyring** og godkend. Det gælder indtil genstart. En grøn prik betyder, at styringen er klar. MAX bruger hver blæsers egen tophastighed, indtil du stopper styringen. Boost viser den resterende tid for 5, 15 eller 30 minutter. Vælg **Tilbage til Mac’ens automatik** for at stoppe før tid.

På ældre Intel MacBook, Air og Pro er styring af én eller to blæsere via applesmc eksperimentel. Disse modeller er kun testet med simulerede sensorer.

## Opdateringer fra version 5.2

Appen spørger GitHub efter nye stabile versioner cirka én gang i døgnet, mens den kører. GitHub modtager din IP-adresse, men ingen temperaturmålinger. Under Opdateringer kan du slå daglig kontrol fra eller selv søge. Gendan automatisk køling før download. Efter kontrol af filen beder appen om lov til at lukke og åbne installationsprogrammet. Godkend installationen dér og åbn appen igen. Den bærbare udgave søger ikke efter opdateringer.
