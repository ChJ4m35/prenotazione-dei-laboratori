# Task 1 — Definire i modelli

Implementa solo i modelli necessari per rappresentare le aule e le prenotazioni. Prima leggi `AGENTS.md`, `pyproject.toml` e il codice già presente. Segui le istruzioni del progetto.

## Requisiti

1. Crea un modello per un’aula con solo i campi indispensabili. Deve avere almeno un nome leggibile e univoco.
2. Crea un modello per una prenotazione collegata a una sola aula. Deve contenere il giorno, l’ora di inizio, l’utente autore e un solo campo data e ora dell’ultimo salvataggio. Il campo utente identifica chi ha creato la prenotazione e conserva sempre quell’identità.
3. Tutte le prenotazioni durano esattamente un’ora. L’ora di inizio deve essere all’inizio di un’ora: sono ammessi, per esempio, 09:00 e 14:00, ma non 09:30 o 14:15. Calcola l’ora di fine aggiungendo un’ora all’ora di inizio; non permettere all’utente di scegliere una durata diversa o un orario di fine incoerente.
4. Rifiuta dati mancanti o non validi e rifiuta una prenotazione se la stessa aula ha già una prenotazione nello stesso giorno che si sovrappone. Con la durata di un’ora, due prenotazioni consecutive che condividono solo l’istante di confine sono ammesse: per esempio, 09:00–10:00 e 10:00–11:00.
5. Il controllo delle sovrapposizioni deve stare nel modello, non solo nell’Admin, in un form, in una vista o in JavaScript. Esegui la validazione del modello anche quando una prenotazione viene salvata direttamente, non solo quando si usa un `ModelForm`. Il controllo deve ignorare la prenotazione stessa quando si modifica una prenotazione già salvata.
6. Aggiungi i vincoli del database compatibili con SQLite per le regole che il database può esprimere. Non creare un sistema aggiuntivo per gestire la concorrenza.
7. Quando una prenotazione viene creata, salva come autore l’utente autenticato che la crea. Quando viene modificata, conserva lo stesso autore originale. A ogni creazione o modifica aggiorna il solo campo data e ora dell’ultimo salvataggio al valore corrente ottenuto con `django.utils.timezone.now()`. La prenotazione deve quindi conservare l’autore e la data dell’ultima creazione o modifica, senza registrare separatamente chi ha fatto l’ultima modifica. Non aggiornare questi dati quando la prenotazione viene solo letta.
8. Il modello non può ricavare da solo l’utente della richiesta HTTP. Non usare variabili globali, variabili di thread o altro stato nascosto. Richiedi un utente esplicito nei metodi di salvataggio ed eliminazione; il task che configura l’Admin dovrà passare `request.user` con questo meccanismo. Usa l’utente ricevuto per impostare l’autore alla creazione e per verificare i permessi quando la prenotazione viene modificata o eliminata.
9. Se il metodo di salvataggio o eliminazione riceve un utente anonimo, nullo o non autenticato, rifiuta l’operazione lanciando `django.core.exceptions.PermissionDenied`. Non salvare né eliminare la prenotazione.
10. Dopo la creazione, consenti di modificare o eliminare una prenotazione solo se l’utente autenticato che esegue l’operazione è lo stesso utente che l’ha creata. Se è un altro utente, rifiuta l’operazione con `PermissionDenied`. Il controllo deve essere applicato dal modello, non solo nascosto nell’interfaccia Admin.

## Limiti

- Non creare viste, URL, template o schermate Admin: sono compiti di altri task.
- Non aggiungere campi come descrizione, capienza, attrezzature, durata, ora di fine, data di creazione separata o data di modifica separata. La durata è fissa a un’ora e l’ora di fine si ricava dall’ora di inizio. La prenotazione conserva l’identità del solo autore originale; le modifiche aggiornano il timestamp, mentre l’autore rimane invariato. Usa una relazione con il modello utente Django e non duplicare il nome dell’autore in un campo di testo.
- Non aggiungere dipendenze.
- Crea le migrazioni necessarie ed eseguile sul database con `uv run python manage.py migrate`.

## Completamento

Il task è completo quando esistono i due modelli essenziali, le regole sopra sono applicate a livello di modello, l’autore originale resta associato alla prenotazione, il timestamp si aggiorna a ogni salvataggio, utenti anonimi e utenti diversi dall’autore non possono salvare o eliminare la prenotazione, le migrazioni sono state create e applicate al database senza errori e non sono state aggiunte funzionalità fuori ambito. Riporta quali file hai modificato e conferma che le migrazioni sono state eseguite.
