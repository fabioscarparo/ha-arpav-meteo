# Le stazioni ARPAV e i loro sensori

> Questa pagina si aggiorna da sola ogni settimana con i dati pubblici ARPAV, tramite `scripts/generate_stations_doc.py`: non modificarla a mano.

Le stazioni ARPAV non hanno tutte gli stessi strumenti e l'integrazione crea solo i sensori che la stazione scelta misura davvero. Se ti manca un sensore, per esempio la pressione, quasi sempre è perché la stazione non ha quello strumento. Con queste tabelle puoi controllarlo prima di scegliere la stazione.

Le tabelle si basano sui dati arrivati all'ultimo aggiornamento: se in quel momento un sensore era fermo, compare come assente finché non torna a trasmettere.

In tutto ci sono 227 stazioni meteo, 118 idrometri, 42 stazioni per la qualità dell'aria, 8 per i pollini e 20 per la luminosità del cielo.

## Indice

- Stazioni meteo: [Belluno](#belluno) (76) · [Padova](#padova) (21) · [Rovigo](#rovigo) (14) · [Treviso](#treviso) (23) · [Udine](#udine) (1) · [Venezia](#venezia) (17) · [Verona](#verona) (25) · [Vicenza](#vicenza) (50)
- [Idrometri](#idrometri) (118)
- [Qualità dell'aria](#qualità-dellaria) (42)
- [Pollini](#pollini) (8)
- [Luminosità del cielo](#luminosità-del-cielo) (20)

## Stazioni meteo

Sono le stazioni tra cui scegli durante la configurazione. Ecco cosa indica ogni colonna e quali sensori ottieni se la stazione ha quello strumento:

| Colonna | Sensori che ottieni | Stazioni |
| :--- | :--- | :---: |
| Temp | temperatura attuale, minima e massima delle ultime 24 ore | 227 |
| Umid | umidità e, insieme alla temperatura, punto di rugiada | 176 |
| Pioggia | pioggia degli ultimi 5 minuti, intensità, totali da 1 a 24 ore e di oggi | 185 |
| Vento | velocità e direzione del vento, massima e raffica delle ultime 24 ore | 161 |
| Press | pressione atmosferica (senza barometro si può prendere dal METAR) | 16 |
| Rad. sol. | radiazione solare e una stima dell'indice UV | 131 |
| Visib. | visibilità (senza sensore si può prendere dal METAR) | 12 |
| Neve | altezza della neve al suolo | 43 |
| Bagn. fogl. | bagnatura fogliare | 50 |

Previsioni, probabilità di pioggia e quota neve arrivano invece dal bollettino della zona, quindi le hai con qualsiasi stazione.

### Belluno

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Agordo | 585 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Andraz - Cernadoi | 1520 m | ✅ | - | - | - | - | - | - | ✅ | - |
| Arabba | 1642 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |
| Auronzo | 849 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Belluno - aeroporto | 379 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | - |
| Biois a Cencenighe | 770 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Cansiglio - Tramedere | 1022 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Caprile | 1007 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Casamazzagno | 1342 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | - |
| Casera Coltrondo | 1929 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Casera Doana | 1887 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Casera Palantina | 1492 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Cima Pradazzo | 2195 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Col dei Baldi | 1913 m | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ | - |
| Col di Pra' | 863 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Col Indes (Tambre) | 1181 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Cordevole di Visdende a Cima Canale | 1246 m | ✅ | - | ✅ | - | - | - | - | ✅ | - |
| Cortina d'Ampezzo - Gilardon | 1271 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |
| Costalta | 1232 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Domegge di Cadore | 822 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Falcade | 1150 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |
| Faloria | 2235 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Faverghera | 1603 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Feltre | 264 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Fener | 175 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Forno di Zoldo - Campo | 872 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |
| Fortogna (Longarone) | 442 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Gares | 1365 m | ✅ | - | ✅ | - | - | - | - | ✅ | - |
| La Guarda (Cesiomaggiore) | 656 m | ✅ | - | ✅ | - | - | - | - | - | - |
| La Secca | 386 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Lamon - Sala | 650 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Longarone | 435 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Malga Campobon (San Pietro di Cadore) | 1939 m | ✅ | - | - | - | - | - | - | - | - |
| Malga Ciapela | 1475 m | ✅ | - | ✅ | - | - | - | - | ✅ | - |
| Malga Losch | 1757 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Marmolada - Punta Rocca | 3250 m | ✅ | - | - | ✅ | - | - | - | - | - |
| Misurina | 1743 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Monte Avena | 1415 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |
| Monte Cherz | 2010 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Monte Piana | 2262 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Monte Rite | 2013 m | ✅ | ✅ | - | ✅ | - | - | - | ✅ | - |
| Monti Alti di Ornella | 2227 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Pale di San Martino | 2580 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Passo Falzarego | 2090 m | ✅ | - | ✅ | ✅ | - | - | - | - | - |
| Passo Falzarego nivo (Q1988) | 1988 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | - |
| Passo Monte Croce Comelico | 1621 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Passo Pordoi | 2154 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Passo Sant'Antonio (nivo) | 1495 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Passo Valles | 2042 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Perarolo | 525 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Pescul | 1402 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Pian del Crep (Val di Zoldo) | 1741 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Podestagno (Cortina d'Ampezzo) | 1316 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Ponte Rio Cordon (Selva di Cadore) | 1764 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Quero | 252 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Ra Valles | 2592 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Rocca Pietore - Boscoverde | 1200 m | ✅ | - | - | - | - | - | - | ✅ | - |
| Rovina di Cancia (Borca di Cadore Q1373) | 1373 m | ✅ | - | - | - | - | - | - | - | - |
| Rovina di Cancia (Q1690) | 1690 m | ✅ | - | - | - | - | - | - | - | - |
| Rovina di Cancia (Q2267) | 2267 m | ✅ | - | - | - | - | - | - | - | - |
| San Martino d'Alpago | 828 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Sant'Andrea (Gosaldo) | 1254 m | ✅ | ✅ | ✅ | ✅ | - | - | - | ✅ | - |
| Sant'Antonio Tortal | 544 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Santa Giustina Bellunese | 278 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Santo Stefano di Cadore | 902 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Sella Ciampigotto | 1783 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Soffranco | 606 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Sospirolo | 426 m | ✅ | - | ✅ | ✅ | - | - | - | - | - |
| Torch | 593 m | ✅ | ✅ | - | ✅ | - | ✅ | - | - | - |
| Tre Cime di Lavaredo | 2375 m | ✅ | ✅ | - | ✅ | - | - | - | ✅ | - |
| Val Salatis | 1990 m | ✅ | ✅ | - | ✅ | - | - | - | ✅ | - |
| Val Visdende (nivo) | 2001 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Valle di Cadore | 794 m | ✅ | - | ✅ | ✅ | - | - | - | - | - |
| Valpore (Seren del Grappa) | 1271 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Vette Feltrine (nivo) | 1912 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Villanova (Borca di Cadore) | 967 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |

### Padova

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Agna | 1 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | ✅ |
| Balduina (Sant'Urbano) | 7 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Bovolenta | 8 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Campodarsego | 16 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | ✅ |
| Cittadella | 46 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | - |
| Codevigo | 0 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Codevigo - Ca' di Mezzo | 1 m | ✅ | ✅ | ✅ | - | - | - | - | - | ✅ |
| Faedo (Cinto Euganeo) | 250 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Galzignano - Ca' Demia | 3 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Grantorto | 32 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Legnaro | 7 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | ✅ |
| Masi | 9 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Montagnana | 12 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Monte Grande (Teolo) | 465 m | ✅ | - | - | - | - | - | - | - | - |
| Ospedaletto Euganeo | 9 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Padova | 11 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Sant'Elena | 8 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Stra | 8 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Teolo | 155 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | - |
| Trebaseleghe | 23 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Tribano | 3 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - |

### Rovigo

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Adria - Bellombra | -1 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Bagnolo di Po - Pellizzare | 6 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Castelnovo Bariano | 10 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | ✅ |
| Concadirame (Rovigo) | 6 m | ✅ | ✅ | ✅ | - | - | - | - | - | ✅ |
| Frassinelle Polesine | 4 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | ✅ |
| Lusia | 6 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Pettorazza Grimani loc. Botti Barbarighe | 2 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Pila - Porto Peschereccio (Porto Tolle) | 1 m | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | - | - |
| Porto Tolle - Pradon | -3 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | - |
| Rosolina - Po di Tramontana | -2 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| San Bellino | 6 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Sant'Apollinare (Rovigo) | 2 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - |
| Trecenta | 9 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Villadose | 0 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | - |

### Treviso

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Breda di Piave - Via Bovon | 17 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Castelfranco Veneto | 49 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Conegliano | 90 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Crespano del Grappa | 404 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Farra di Soligo | 169 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Follina | 208 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Gaiarine | 17 m | ✅ | ✅ | ✅ | - | - | - | - | - | ✅ |
| Maser | 100 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Mogliano Veneto | 5 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - |
| Monte Cesen | 1552 m | ✅ | ✅ | - | ✅ | - | - | - | - | - |
| Montebelluna loc. Contea | 107 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Monticano a Gorgo al Monticano | 5 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Nervesa della Battaglia | 80 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Nogarolo di Tarzo | 329 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Ponte di Piave | 3 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Roncade | 7 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Treviso | 19 m | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - | - |
| Valdobbiadene - Bigolino | 225 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Vazzola - Tezze | 40 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Villorba | 41 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Vittorio Veneto | 123 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Volpago del Montello | 122 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Zero Branco | 18 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |

### Udine

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Sappada | 1265 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |

### Venezia

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Bibione | 0 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Campagna Lupia - Valle Averto | 0 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Cavallino Treporti | 1 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ |
| Cavarzere | -2 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Chioggia (centro) | 2 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Chioggia - Sant'Anna | 0 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Eraclea | -1 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Eraclea - Torre di Fine | -1 m | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | - | - |
| Favaro Veneto | 2 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Fossalta di Portogruaro | 3 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Jesolo - Cortellazzo | 2 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Lugugnana (Portogruaro) | 0 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Marcon loc. Zuccarello | 1 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Mira | 3 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | ✅ |
| Noventa di Piave - Grassaga | 1 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Portogruaro - Lison | 2 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - |
| Venezia - Istituto Cavanis | 18 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | - |

### Verona

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Arcole | 27 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Bardolino - Calmasino | 160 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | ✅ |
| Bosco Chiesanuova | 1051 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Buttapietra | 39 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Caprino Veronese - Platano | 275 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Castelnuovo del Garda | 120 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Colognola ai Colli | 34 m | ✅ | ✅ | ✅ | - | - | - | - | - | ✅ |
| Dolce' | 105 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Grezzana | 156 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Gua' a Cologna Veneta | 21 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Illasi | 144 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Marano di Valpolicella | 284 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Monte Baldo | 1756 m | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ | - |
| Monte Tomba | 1624 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Peschiera - Dolci | 100 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Roverchiara | 17 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - |
| Salizzole | 21 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| San Bortolo | 935 m | ✅ | - | ✅ | ✅ | - | - | - | - | - |
| San Giovanni Ilarione | 317 m | ✅ | - | ✅ | - | - | - | - | - | - |
| San Pietro in Cariano | 127 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | - |
| Sorga' | 24 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Valeggio sul Mincio | 120 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Vangadizza (Legnago) | 12 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Verona - Santa Caterina | 57 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Villafranca di Verona | 67 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | - |

### Vicenza

| Stazione | Quota | Temp | Umid | Pioggia | Vento | Press | Rad. sol. | Visib. | Neve | Bagn. fogl. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Agno a Ponte Brogliano | 155 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Agno a Recoaro Terme | 471 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Asiago - aeroporto | 1016 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | - |
| Astico a Lugo di Vicenza | 143 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Astico a Pedescala | 307 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Barbarano Vicentino | 16 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Bassano del Grappa | 127 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Breganze | 196 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Brendola | 84 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Brustole' (Velo d'Astico) | 331 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Campomolon | 1732 m | ✅ | - | - | ✅ | - | - | - | ✅ | - |
| Castana | 420 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Chiampo | 151 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Cima Dodici | 1965 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Contra' Doppio (Posina) | 724 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Crespadoro | 374 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Crosara (Marostica) | 429 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Dolina Campoluzzo (Monte Lozze) | 1768 m | ✅ | ✅ | - | - | - | - | - | - | - |
| Gallio | 1176 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Grumolo delle Abbadesse | 26 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Gua' a Ponte Gua' | 71 m | ✅ | - | ✅ | ✅ | - | - | - | - | - |
| Isola Vicentina | 72 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Lonigo | 29 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Lusiana | 767 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Malga Larici | 1606 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Malo | 98 m | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | - | ✅ |
| Molini (Laghi) | 623 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Monte Grappa | 1540 m | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ | - |
| Monte Lisser | 1422 m | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ | - |
| Monte Summano | 597 m | ✅ | ✅ | - | - | - | - | - | - | - |
| Monte Verena | 2008 m | ✅ | - | - | ✅ | - | - | - | - | - |
| Montecchio Precalcino | 75 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | ✅ |
| Montegalda | 22 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | - | ✅ |
| Passo Campogrosso | 1462 m | ✅ | ✅ | - | ✅ | - | ✅ | - | ✅ | - |
| Passo Santa Caterina (Valdagno) | 807 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Passo Xomo (Posina) | 1051 m | ✅ | ✅ | ✅ | ✅ | - | - | - | ✅ | - |
| Piana di Marcesina - Rendole | 1310 m | ✅ | ✅ | ✅ | ✅ | - | - | - | ✅ | - |
| Pove del Grappa - Costalunga | 669 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Recoaro Mille | 1073 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | ✅ | - |
| Retrone a Vicenza S.Agostino | 28 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Rifugio la Guardia (Recoaro Terme) | 1130 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Rosa' | 88 m | ✅ | ✅ | ✅ | ✅ | - | - | - | - | - |
| Solagna Villaggio del sole | 1154 m | ✅ | - | - | - | - | - | - | - | - |
| Staro (Valli del Pasubio) | 602 m | ✅ | - | - | - | - | - | - | - | - |
| Tonezza del Cimone | 1134 m | ✅ | - | - | - | - | - | - | - | - |
| Trissino | 264 m | ✅ | ✅ | ✅ | - | - | - | - | - | - |
| Turcati (Recoaro Terme) | 714 m | ✅ | ✅ | ✅ | - | - | ✅ | - | - | - |
| Valdagno | 229 m | ✅ | - | ✅ | - | - | - | - | - | - |
| Valli del Pasubio | 602 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |
| Vicenza - Sant'Agostino | 29 m | ✅ | ✅ | ✅ | ✅ | - | ✅ | - | - | - |

## Idrometri

Tutti gli idrometri misurano il livello del fiume e la sua tendenza; la portata solo quelli segnati.

| Stazione | Provincia | Portata |
| :--- | :--- | :---: |
| A7P - Malcontenta | Venezia | ✅ |
| Adige a Albaredo | Verona | - |
| Adige a Badia Polesine | Rovigo | - |
| Adige a Boara Pisani | Padova | ✅ |
| Adige a Cavarzere | Venezia | - |
| Adige a Legnago | Verona | - |
| Adige a Pescantina | Verona | ✅ |
| Adige a Verona | Verona | ✅ |
| Agno a Ponte Brogliano | Vicenza | - |
| Agno a Recoaro Terme | Vicenza | - |
| Alpone a Monteforte | Verona | - |
| Alpone a S.Bonifacio | Verona | - |
| Ansiei a Ponte Malon | Belluno | - |
| Ardo a Fisterre (Belluno) | Belluno | - |
| Astico a Lugo di Vicenza | Vicenza | - |
| Astico a Pedescala | Vicenza | - |
| Avenale a Castelfranco Veneto | Treviso | - |
| B2P - Zero | Venezia | ✅ |
| Bacchiglione a Bovolenta | Padova | - |
| Bacchiglione a Longare | Vicenza | - |
| Bacchiglione a Montegalda | Vicenza | ✅ |
| Bacchiglione a Padova Voltabarozzo | Padova | - |
| Bacchiglione a Ponte Marchese | Vicenza | - |
| Bacchiglione a Ponte San Nicolo' | Padova | ✅ |
| Bacchiglione a Vicenza | Vicenza | - |
| Biois a Cencenighe | Belluno | - |
| Biois a Vallada | Belluno | - |
| Bisatto a Vo' Vecchio | Padova | - |
| Boite a Cancia | Belluno | ✅ |
| Boite a Podestagno | Belluno | ✅ |
| Boite a Socol (Cortina) | Belluno | ✅ |
| Brendola a Sarego | Vicenza | - |
| Brenta a Barzizza | Vicenza | ✅ |
| Brenta a Enego | Vicenza | - |
| Brenta a Limena | Padova | - |
| Brenta a Pontevigodarzere | Padova | - |
| Brenta a Stra | Venezia | - |
| Brenta a Vigonovo | Venezia | ✅ |
| C2P - Marzenego | Venezia | ✅ |
| Cagnola a Bovolenta | Padova | ✅ |
| Canal Bianco a Ca' Moro Dona' | Rovigo | - |
| Canal Bianco a Fenil del Turco | Rovigo | - |
| Canal Bianco a Zelo | Rovigo | - |
| Canal Bianco ad Adria | Rovigo | - |
| Caorame a Pont (Feltre) | Belluno | ✅ |
| Cassa di espansione del fiume Gua' a Ponte Asse | Vicenza | - |
| Chiampo a Chiampo | Vicenza | ✅ |
| Chiampo a S.Vito Veronese | Verona | - |
| Colmeda a Pedavena | Belluno | ✅ |
| Cordevole a Ponte Mas | Belluno | - |
| Cordevole a Sass Muss | Belluno | - |
| Cordevole a Saviner | Belluno | ✅ |
| Cordevole ad Agordo | Belluno | - |
| Cordevole ad Alleghe | Belluno | ✅ |
| Cordevole di Visdende a Cima Canale | Belluno | - |
| D2P - Canale Morto | Venezia | ✅ |
| Fiorentina a Sottorovei | Belluno | ✅ |
| Frassine a Borgofrassine | Padova | - |
| Frassine a Brancaglia | Padova | - |
| Fratta a S.Salvaro | Padova | ✅ |
| Fratta a Valli Mocenighe | Padova | - |
| G1P - Vela | Venezia | ✅ |
| Gorzone a Carmignano | Padova | - |
| Gorzone a Stanghella | Padova | - |
| Gua' a Cologna Veneta | Verona | - |
| Gua' a Lonigo | Vicenza | ✅ |
| Gua' a Ponte Arzignano | Vicenza | - |
| Gua' a Ponte Asse | Vicenza | - |
| Gua' a Ponte Gua' | Vicenza | - |
| Illasi a Badia Calavena (BIM Adige) | Verona | - |
| Lago di Garda a Peschiera Navigarda | Verona | - |
| Lemene a Portogruaro | Venezia | - |
| Livenza a Cessalto | Treviso | - |
| Livenza a La Salute di Livenza | Venezia | - |
| Livenza a Meduna di Livenza | Treviso | ✅ |
| Livenza a Motta di Livenza | Treviso | - |
| Livenza a Portobuffole' | Treviso | - |
| Maè a Maresòn (Val di Zoldo) | Belluno | ✅ |
| Meschio a Borgo Campion | Treviso | ✅ |
| Meschio a Cordignano | Treviso | - |
| Meschio a Vittorio Veneto | Treviso | ✅ |
| Mis a Gena (Sospirolo) | Belluno | ✅ |
| Monticano a Fontanelle | Treviso | ✅ |
| Monticano a Gorgo al Monticano | Treviso | - |
| Monticano a Oderzo | Treviso | - |
| Monticano a Vazzola | Treviso | - |
| Muson dei Sassi a Cadoneghe | Padova | - |
| Muson dei Sassi a Castelfranco Veneto | Treviso | ✅ |
| Muson dei Sassi ad Asolo | Treviso | - |
| Padola a Santo Stefano | Belluno | ✅ |
| Piave a Belluno Ponte Vittoria | Belluno | ✅ |
| Piave a Busche | Belluno | - |
| Piave a Davestra | Belluno | - |
| Piave a Eraclea | Venezia | - |
| Piave a Longarone | Belluno | - |
| Piave a Nervesa della Battaglia | Treviso | - |
| Piave a Ponte della Lasta | Belluno | ✅ |
| Piave a Ponte di Piave | Treviso | - |
| Piave a S.Dona' di Piave | Venezia | - |
| Piave a Segusino | Treviso | ✅ |
| Po a Cavanella Po | Rovigo | - |
| Po a Ficarolo | Rovigo | ✅ |
| Po a Pila | Rovigo | - |
| Po a Polesella | Rovigo | - |
| Po a Porto Barricata | Rovigo | - |
| Po a Porto Levante | Rovigo | - |
| Poscola a Trissino | Vicenza | - |
| Posina a Bazzoni (Posina) | Vicenza | ✅ |
| Posina a Stancari | Vicenza | - |
| Retrone a Creazzo | Vicenza | - |
| Retrone a Vicenza S.Agostino | Vicenza | - |
| Sile a Santa Cristina | Treviso | - |
| Sonna a Feltre | Belluno | - |
| Squaranto a Pigozzo | Verona | - |
| Stizzon a Seren del Grappa | Belluno | - |
| Tesina a Bolzano Vicentino | Vicenza | ✅ |
| Tesina Padovano a Veggiano | Padova | - |
| Turriga a Visome (Belluno) | Belluno | - |

## Qualità dell'aria

Le stazioni che puoi scegliere per PM10, PM2.5 e ozono: non tutte misurano i tre inquinanti.

| Stazione | Comune | Prov. | Tipo | PM10 | PM2.5 | Ozono |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| Adria | Adria | RO | Fondo | ✅ | - | ✅ |
| Alta Padovana | Santa Giustina in Colle | PD | Fondo | ✅ | - | ✅ |
| Aps1 | Padova | PD | Industriale | ✅ | ✅ | ✅ |
| Aps2 | Padova | PD | Industriale | ✅ | ✅ | ✅ |
| Area Feltrina | Feltre | BL | Fondo | ✅ | ✅ | ✅ |
| Asiago Cima Ekar | Asiago | VI | Fondo | - | - | ✅ |
| Badia Polesine | Badia Polesine | RO | Fondo | ✅ | - | ✅ |
| Bassano del Grappa | Bassano del Grappa | VI | Fondo | ✅ | ✅ | ✅ |
| BL - La Cerva | Belluno | BL | Traffico | ✅ | - | - |
| BL - Parco Citta' di Bologna | Belluno | BL | Fondo | ✅ | ✅ | ✅ |
| Boscochiesanuova | Boscochiesanuova | VR | Fondo | ✅ | - | ✅ |
| Conegliano | Conegliano | TV | Fondo | ✅ | ✅ | ✅ |
| Este | Este | PD | Industriale | ✅ | ✅ | ✅ |
| Legnago | Legnago | VR | Fondo | ✅ | - | ✅ |
| Mansue' | Mansue' | TV | Fondo | ✅ | ✅ | ✅ |
| Monselice | Monselice | PD | Fondo | ✅ | ✅ | ✅ |
| Parco Colli Euganei | Cinto Euganeo | PD | Fondo | ✅ | - | ✅ |
| PD - Arcella | Padova | PD | Traffico | ✅ | - | - |
| PD - Granze | Padova | PD | Industriale | ✅ | - | - |
| PD - Mandria | Padova | PD | Fondo | ✅ | ✅ | ✅ |
| Pederobba | Pederobba | TV | Fondo | ✅ | ✅ | - |
| Pieve d'Alpago | Pieve d'Alpago | BL | Fondo | ✅ | - | ✅ |
| Portogruaro | Venezia | VE | Fondo | - | ✅ | - |
| RO - Borsea | Rovigo | RO | Fondo | ✅ | - | ✅ |
| RO - Largo Martiri | Rovigo | RO | Traffico | ✅ | ✅ | ✅ |
| S. Bonifacio | San Bonifacio | VR | Traffico | ✅ | - | ✅ |
| S.Dona' di Piave | San Dona' di Piave | VE | Fondo | ✅ | ✅ | ✅ |
| Schio | Schio | VI | Fondo | ✅ | ✅ | ✅ |
| TV - S. Agnese | Treviso | TV | Traffico | ✅ | - | - |
| TV - Via Lancieri | Treviso | TV | Fondo | ✅ | ✅ | ✅ |
| VE - Malcontenta | Venezia | VE | Industriale | ✅ | ✅ | - |
| VE - Parco Bissuola | Venezia | VE | Fondo | ✅ | - | ✅ |
| VE - Punta Fusina | Venezia | VE | Industriale | ✅ | ✅ | - |
| VE - Sacca Fisola | Venezia | VE | Fondo | ✅ | - | ✅ |
| VE - Via Beccaria | Venezia | VE | Traffico | ✅ | - | ✅ |
| VE - Via Tagliamento | Venezia | VE | Traffico | ✅ | - | - |
| VE- Rio Novo | Venezia | VE | Traffico | ✅ | - | - |
| VI - Ferrovieri | Vicenza | VI | Fondo | ✅ | ✅ | ✅ |
| VI - Quartiere Italia | Vicenza | VI | Fondo | ✅ | ✅ | ✅ |
| VI - S. Felice | Vicenza | VI | Traffico | ✅ | - | - |
| VR- Borgo Milano | Verona | VR | Traffico | ✅ | - | - |
| VR-Giarol Grande | Verona | VR | Fondo | ✅ | ✅ | ✅ |

## Pollini

Le stazioni della rete ARPAV che contano i pollini allergenici nell'aria.

| Stazione | Prov. | Sede |
| :--- | :--- | :--- |
| Belluno | BL | Località Cusighe - Belluno |
| Feltre (BL) | BL | Via Bagnols sur Cèze, 3 - Feltre |
| Padova | PD | Via Giustiniani, 2 c/o Università degli Studi di Padova - Medicina del Lavoro |
| Rovigo | RO | Viale V.Alfieri, 43 - Rovigo c/o Ipsia Giuseppe Marchesini - Rovigo |
| Treviso | TV | Via Santa Barbara, 5/a - Treviso |
| Venezia Mestre | VE | Via Torino, 110 - Venezia |
| Verona | VR | Strada le Grazie, 8 - Verona |
| Vicenza | VI | Via Zamenhof, 353/355 - Vicenza |

## Luminosità del cielo

Le stazioni che misurano quanto è luminoso il cielo di notte, usate dall'opzione che ne archivia i dati.

| Stazione | Provincia |
| :--- | :--- |
| Arcugnano | Vicenza |
| Arson | Belluno |
| Campofontana | Verona |
| Casera Razzo | Belluno |
| Cima Ekar | Vicenza |
| Eraclea | Venezia |
| Masi | Padova |
| Monte Baldo | Verona |
| Nove | Vicenza |
| Padova | Padova |
| Passo Falzarego | Belluno |
| Passo Monte Croce | Belluno |
| Passo Valles | Belluno |
| Pennar | Vicenza |
| Piadera | Padova |
| Pradon | Rovigo |
| Rovigo | Rovigo |
| Sorga' | Verona |
| TESS Padova | Padova |
| Treviso | Treviso |
