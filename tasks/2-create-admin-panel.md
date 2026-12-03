# Task 2 — Configurare il pannello Admin

Implementa solo la gestione di aule e prenotazioni nel pannello Django Admin. Prima leggi `AGENTS.md` e il codice del progetto, inclusi i modelli prodotti dal task 1. Segui le istruzioni del progetto.

## Requisiti

1. Registra i modelli Aula e Prenotazione nell’Admin Django.
2. Un amministratore autenticato deve poter aggiungere, vedere e modificare aule e prenotazioni dal percorso `/admin/`.
3. Nella lista delle prenotazioni mostra almeno aula, giorno, ora di inizio e ora di fine. Ordina le prenotazioni per giorno e ora di inizio, se i campi dei modelli lo consentono.
4. L’Admin deve usare gli stessi controlli del modello. Se una prenotazione è invalida o sovrapposta, mostra l’errore di validazione e non salvarla.
5. Mantieni l’accesso all’Admin protetto dall’autenticazione Django. Non aggiungere una nuova schermata amministrativa pubblica.

## Limiti

- Non modificare i modelli o le regole di sovrapposizione, salvo una correzione strettamente necessaria per far funzionare l’Admin; se serve, documentala chiaramente.
- Non creare la pagina pubblica `/`, né nuove viste o URL per le prenotazioni.
- Non aggiungere dashboard, statistiche, ruoli personalizzati, campi, dipendenze o funzioni non richieste.
- Non sostituire o ridisegnare il pannello Django Admin.

## Completamento

Il task è completo quando i due modelli sono gestibili da `/admin/`, le informazioni richieste sono visibili nell’elenco e l’Admin rifiuta le prenotazioni invalide tramite la validazione del modello. Riporta quali file hai modificato e quali controlli hai eseguito.
