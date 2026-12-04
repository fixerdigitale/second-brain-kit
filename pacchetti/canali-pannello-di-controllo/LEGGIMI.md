# Pannello di controllo locale

**Cosa fa.** `pannello.py` legge i file locali del kit e genera un solo `pannello.html`. La pagina risponde a cinque domande: cosa aspetta me, cosa sta succedendo, cosa è stato prodotto, quanto costa, chi può vedere cosa. Non avvia server e non usa la rete.

**Richiede.** Solo Python 3 e un browser. Riconosce `TASK.md`, `DA-APPROVARE.md`, `ELEMENTI.md`, il brief più recente, gli esiti dei controlli di salute, il semaforo dei consumi e un eventuale file degli accessi.

**Dove si copia.** Copia `pannello.py` dove tieni gli strumenti. Indica con `--cartella` la radice che contiene i file del kit. Puoi scegliere il file finale con `--uscita`.

**Come si usa.** `python pannello.py --cartella <cartella-vault> --uscita <cartella-vault>/pannello.html`. Poi apri `pannello.html` con un doppio clic. Rilancia il comando quando cambiano i file.

**Come si prova.** Crea una cartella di prova con `TASK.md`, `DA-APPROVARE.md` ed `ELEMENTI.md`. Genera il pannello e aprilo senza connessione. Le cinque domande devono comparire e il contenuto dei tre file deve stare nella sezione giusta.

**Come si toglie.** Cancella lo script e `pannello.html`. I file sorgente non vengono modificati.

**Attenzione.** La pagina è locale ma contiene una copia leggibile dei file. Chi può aprire l'HTML può leggere tutto ciò che è entrato nel pannello. Non mettere credenziali nei file sorgente e non pubblicare l'HTML.

## English

`pannello.py` reads local kit files and generates one self-contained `pannello.html` answering five questions: what waits for me, what is happening, what was produced, what it costs, and who can see what. It starts no server and uses no network. Run `python pannello.py --cartella <vault> --uscita <vault>/pannello.html`, then open the result with a double click. Delete the script and HTML to remove it; source files are never changed.
