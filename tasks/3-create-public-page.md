# Task 3 — Creare la pagina pubblica

Implementa solo la pagina pubblica di consultazione delle prenotazioni. Prima leggi `AGENTS.md`, il codice del progetto, i modelli e `templates/base.html`. Segui le istruzioni del progetto.

## Requisiti

1. Configura il percorso `/` per mostrare le prenotazioni del giorno scelto.
2. La pagina deve essere accessibile senza login. Deve essere di sola consultazione: da qui non si possono creare, modificare o cancellare aule o prenotazioni.
3. Permetti di scegliere il giorno con un normale campo HTML per la data. Leggi il giorno dalla query string `?giorno=AAAA-MM-GG`.
4. Se il giorno non è specificato, mostra le prenotazioni di oggi. Se il valore ricevuto non è una data valida, mostra un messaggio chiaro e non generare un errore server.
5. Mostra per ogni prenotazione almeno il nome dell’aula, l’ora di inizio e l’ora di fine. Ordina i risultati per ora di inizio e poi per aula, se i campi disponibili lo permettono.
6. Quando per il giorno scelto non ci sono prenotazioni, mostra un messaggio semplice che lo dica.
7. Estendi `templates/base.html` e usa componenti Basecoat UI documentati, se adatti. Non creare componenti o un sistema grafico nuovi. Copia il markup e le classi dai componenti documentati da Basecoat; non inventare classi pensando che appartengano alla libreria.
8. La pagina deve avere un layout curato, non contenuti attaccati al bordo sinistro e allargati per tutta la finestra. Usa un contenitore centrale con larghezza massima di circa 64rem, margini automatici e padding laterale che si riduce su schermi piccoli. Lascia spazio visibile tra intestazione, selezione del giorno e risultati.
9. Crea una gerarchia visiva chiara: titolo della pagina in alto, poi un riquadro per la scelta della data, poi il giorno mostrato e infine le prenotazioni. Usa dimensioni e pesi del testo diversi per titolo, intestazioni e dettagli; non rendere tutto grande uguale.
10. Metti il filtro della data in un componente Basecoat `card` o altro contenitore documentato. Mantieni etichetta, campo data e pulsante vicini; su desktop possono stare sulla stessa riga, su mobile devono andare a capo senza uscire dallo schermo. Usa componenti Basecoat documentati per campo, etichetta e pulsante.
11. Presenta ogni prenotazione in una riga o scheda ordinata, con nome dell’aula ben visibile e fascia oraria leggibile a colpo d’occhio. Se scegli una tabella, usa il componente Table documentato da Basecoat e assicurati che sia leggibile anche su mobile. Lo stato senza prenotazioni deve essere mostrato in un riquadro con spaziatura adeguata, non come una frase isolata sul bordo della pagina.
12. Usa il CSS personalizzato solo per impaginazione, larghezza del contenuto, spaziatura e adattamento agli schermi. Non ricreare con CSS pulsanti, campi, schede o tabelle che Basecoat fornisce già. Mantieni contrasto del testo e sfondo sufficiente e non aggiungere immagini decorative non richieste.

## Limiti

- Non aggiungere o modificare modelli e regole di validazione.
- Non aggiungere funzioni di prenotazione o autenticazione alla pagina pubblica.
- Non aggiungere API, dipendenze, filtri o funzioni non richieste.
- Non modificare il pannello Admin.

## Completamento

Il task è completo quando `/` è pubblica, mostra il giorno richiesto con i dati ordinati, gestisce il giorno mancante o non valido e indica chiaramente quando non ci sono prenotazioni. La pagina deve avere un contenuto centrato e non allargato a tutta la finestra, una gerarchia visiva chiara, componenti Basecoat visibili e un layout utilizzabile sia da desktop sia da telefono. Verifica che il CSS Basecoat sia effettivamente caricato e che i componenti non appaiano come HTML senza stile. Riporta quali file hai modificato e quali controlli hai eseguito.
