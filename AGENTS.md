# Istruzioni per gli agenti

Questo progetto è una webapp Django per prenotare aule. Segui queste istruzioni in ogni modifica.

## Requisiti

- Gli utenti amministratori possono entrare nel pannello Django Admin, aggiungere aule e creare prenotazioni.
- Chiunque può aprire `/`, scegliere o indicare un giorno e vedere le prenotazioni di quel giorno. La pagina è consultabile senza autenticazione.
- Non permettere prenotazioni sovrapposte per la stessa aula. Considera sovrapposte anche le prenotazioni che iniziano o finiscono nello stesso momento, se gli orari si intersecano.
- Le regole che rendono valida una prenotazione devono essere controllate dai modelli. Non affidarti solo a form, viste o JavaScript: una prenotazione non valida deve essere rifiutata anche se il modello viene usato da un altro punto del progetto.
- Mantieni i modelli e la struttura dell'applicazione essenziali. Aggiungi solo campi, modelli e regole necessari ai requisiti.
- Per l'interfaccia usa componenti e convenzioni della libreria [Basecoat UI](https://basecoatui.com/). Riusa i componenti documentati; non inventare componenti o sistemi di design nuovi.

## Do

- Esegui solo le modifiche chieste nel task assegnato. Non aggiungere funzioni, campi, pagine, dipendenze, refactoring o miglioramenti non richiesti.
- Considera il task finito solo quando tutti i requisiti e i criteri di completamento scritti nel task sono soddisfatti. Controlla il risultato e correggi i problemi pertinenti prima di fermarti; non lasciare parti richieste a metà.
- Prima di modificare il codice, guarda i modelli, le viste, gli URL, i template e le dipendenze già presenti. Segui le convenzioni esistenti quando sono compatibili con questi requisiti.
- Tieni la gestione di aule e prenotazioni nel pannello Django Admin, a meno che il progetto non abbia già un'interfaccia amministrativa esplicitamente richiesta.
- Per ogni prenotazione controlla almeno che aula, data e orari siano presenti e validi, che l'orario di fine sia successivo a quello di inizio e che non esista un'intersezione con un'altra prenotazione della stessa aula.
- Metti i controlli nel modello e usa i normali meccanismi di validazione Django. Quando possibile, aggiungi anche vincoli del database per le regole che il database può esprimere.
- Mostra in `/` le prenotazioni filtrate per il giorno richiesto; valida il giorno e usa un giorno predefinito sensato se non è specificato.
- Fai modifiche piccole e direttamente collegate alla richiesta. Aggiorna migrazioni e registrazione nell'Admin quando servono.
- Se una regola non è esprimibile come vincolo del database usato dal progetto, mantieni il controllo nel modello e spiega brevemente il limite.

## Not to do

- Non consentire a utenti non amministratori di aggiungere aule o creare/modificare prenotazioni.
- Non richiedere login per consultare la pagina pubblica `/`.
- Non consentire prenotazioni sovrapposte della stessa aula, nemmeno se arrivano da Admin, form, vista, shell o altro codice.
- Non mettere la logica essenziale di validazione solo nell'interfaccia, nei form, nelle viste o in JavaScript.
- Non aggiungere modelli, campi, livelli di astrazione, dipendenze o funzionalità non necessari ai requisiti.
- Non sostituire o riorganizzare parti non coinvolte nella richiesta.
- Non creare componenti grafici personalizzati quando Basecoat UI documenta già un componente adatto. Non inventare una libreria di componenti parallela.
