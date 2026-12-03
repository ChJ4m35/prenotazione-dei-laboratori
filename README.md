# Prenotazione delle aule

Progetto didattico per gli studenti delle classi IV e V dell’**IIS Leonardo da Vinci di Portogruaro**.

**5 dicembre 2026 · Aula Magna**

Questa guida spiega come scaricare il progetto e avviarlo sul proprio computer Linux. Non serve conoscere già Django: basta seguire i passaggi nell’ordine.

## 1. Apri il Terminale

Il Terminale è l’app in cui si scrivono comandi. Su Ubuntu spesso si apre con `Ctrl` + `Alt` + `T`.

I comandi qui sotto sono per **Ubuntu e Debian**. Su un’altra distribuzione Linux, usa il suo gestore di pacchetti per installare `curl` e `git`.

Installa gli strumenti necessari:

```bash
sudo apt update
sudo apt install -y curl git
```

Quando il Terminale chiede la password, scrivila e premi Invio. Mentre la scrivi non vedrai comparire caratteri: è normale.

## 2. Installa uv e Python

Questo progetto richiede **Python 3.14 o più recente**. `uv` è lo strumento che scarica la versione corretta di Python, prepara un ambiente separato per il progetto e installa Django e le altre dipendenze.

Installa `uv` con il comando indicato nella [guida ufficiale di uv](https://docs.astral.sh/uv/getting-started/installation/):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Chiudi e riapri il Terminale, poi verifica l’installazione:

```bash
uv --version
```

Scarica Python 3.14:

```bash
uv python install 3.14
```

Non occorre installare Python separatamente dal sito Python: `uv` scarica una versione adatta al progetto. Se vuoi consultare il sito ufficiale, è [python.org/downloads](https://www.python.org/downloads/).

## 3. Scarica il progetto

Scarica una copia del progetto da GitHub:

```bash
git clone https://github.com/ChJ4m35/prenotazione-dei-laboratori.git
```

Entra nella cartella appena scaricata:

```bash
cd prenotazione-dei-laboratori
```

## 4. Prepara il progetto

Installa le dipendenze e crea l’ambiente Python del progetto:

```bash
uv sync
```

Il comando crea la cartella `.venv` e usa il file `uv.lock` per installare le versioni previste.

Il progetto ha bisogno di una chiave segreta locale. Crea il file `.env`:

```bash
nano .env
```

Scrivi queste due righe:

```env
SECRET_KEY=chiave-segreta-solo-per-il-computer-locale
DEBUG=True
```

Per salvare in `nano`, premi `Ctrl` + `O`, poi Invio. Per uscire, premi `Ctrl` + `X`.

Questa chiave è solo per avviare il progetto sul tuo computer. Non pubblicare il file `.env` e non usare questa chiave per mettere online un sito.

## 5. Prepara il database e avvia il sito

Prepara il database locale:

```bash
uv run python manage.py migrate
```

Avvia il server:

```bash
uv run python manage.py runserver
```

Lascia aperto il Terminale mentre usi il sito. Nel browser visita:

- <http://127.0.0.1:8000/admin/> per il pannello amministrativo.
- <http://127.0.0.1:8000/> per la pagina principale.

Per fermare il server, torna al Terminale e premi `Ctrl` + `C`.

## Creare un utente amministratore

Per entrare nel pannello `/admin/`, crea un utente amministratore. Ferma il server con `Ctrl` + `C`, poi esegui:

```bash
uv run python manage.py createsuperuser
```

Segui le domande nel Terminale per scegliere nome utente, email e password. Poi avvia di nuovo il server con `uv run python manage.py runserver` e accedi a `/admin/`.

## Se qualcosa non funziona

- **`uv: command not found`**: chiudi e riapri il Terminale. Se il problema continua, ripeti il passaggio 2 e segui le istruzioni di uv per aggiungerlo al `PATH`.
- **Errore che richiede Python 3.14**: nella cartella del progetto esegui `uv python install 3.14` e poi `uv sync`.
- **Errore che manca `SECRET_KEY`**: controlla di avere creato `.env` nella cartella del progetto e che contenga la riga `SECRET_KEY=...`.
- **La pagina non si apre**: controlla che il comando `runserver` sia ancora in esecuzione e visita `http://127.0.0.1:8000/`.

## Stato del progetto

Al momento il progetto contiene la configurazione Django e l’accesso al pannello amministrativo. La pagina `/` e le funzioni per creare e vedere le prenotazioni devono ancora essere sviluppate.
