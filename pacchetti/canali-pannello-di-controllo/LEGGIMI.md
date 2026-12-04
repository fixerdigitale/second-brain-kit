# Pannello di controllo locale

**Cosa fa.** `pannello.py` legge i file locali del kit e genera un solo `pannello.html`. La pagina risponde a cinque domande: cosa aspetta me, cosa sta succedendo, cosa è stato prodotto, quanto costa, chi può vedere cosa. Non avvia server e non usa la rete.

**Richiede.** Solo Python 3 e un browser. Nella cartella riconosce `DA-APPROVARE.md`, `DA-RIVEDERE.md` (il lavoro della notte), `TASK.md`, `ELEMENTI.md`, il brief più recente (`brief/AAAA-MM-GG.md`) e un eventuale `ACCESSI.md`. Fuori dalla cartella legge, se ci sono, lo stato dei controlli di salute (`~/.controlli-salute/stato.json`, si cambia con `--salute`) e l'ultima lettura dei limiti dell'abbonamento (`~/.claude/limiti-ultimi.json`, si cambia con `--limiti`). Salta le cartelle nascoste come `.git` e `.obsidian`.

**Dove si copia.** Copia `pannello.py` dove tieni gli strumenti. Indica con `--cartella` la radice che contiene i file del kit. Puoi scegliere il file finale con `--uscita`.

**Come si usa.** `python pannello.py --cartella <cartella-vault> --uscita <cartella-vault>/pannello.html`. Poi apri `pannello.html` con un doppio clic. Rilancia il comando quando cambiano i file.

Prima di copiare un file nella pagina, lo script usa `cerca_segreti.py` se si trova accanto a `pannello.py` o se lo indico con `--scanner <percorso>`. Altrimenti fa un controllo minimo, che copre solo `sk-`, `ghp_`, `AKIA` e le chiavi private PEM: per coprire di più metti `cerca_segreti.py` del kit accanto a `pannello.py` o passa `--scanner <percorso>`. Lo scanner legge una copia con nome neutro: il nome del file (`ACCESSI.md`, `chiavi.md`) non basta a escluderlo, conta il contenuto. Un file sospetto viene sostituito da `escluso: sembra contenere una chiave`. Di ogni file entrano al massimo 200 KB; oltre quel limite compaiono le prime righe e `… file tagliato`.

**Come si prova.** Crea una cartella di prova con `TASK.md`, `DA-APPROVARE.md` ed `ELEMENTI.md`. Genera il pannello e aprilo senza connessione. Le cinque domande devono comparire e il contenuto dei tre file deve stare nella sezione giusta.

**Come si toglie.** Cancella lo script e `pannello.html`. I file sorgente non vengono modificati.

**Attenzione.** La pagina è locale ma contiene una copia leggibile dei file. Chi può aprire l'HTML può leggere tutto ciò che è entrato nel pannello. Il filtro riduce il rischio, ma non sostituisce una buona separazione delle credenziali. Non pubblico l'HTML.

## English

`pannello.py` reads local kit files and generates one self-contained `pannello.html` answering five questions. It starts no server and uses no network. Before including a file it uses a nearby or `--scanner` secret scanner, otherwise a minimal built-in check that only covers `sk-`, `ghp_`, `AKIA` and PEM private keys; to cover more, put the kit's `cerca_segreti.py` next to `pannello.py` or pass `--scanner`. The scanner sees a neutrally named copy, so a file name like `ACCESSI.md` alone never excludes it; only its content does. Suspicious files are excluded and each file is capped at 200 KB. Run `python pannello.py --cartella <vault> --uscita <vault>/pannello.html`, then open the result with a double click.
