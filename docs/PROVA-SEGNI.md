# Prova dei segni su una home finta

La prova usa una home finta con questi soli elementi:

- un `~/.claude/CLAUDE.md` con 3 sezioni `##`;
- 3 hook: domanda breve, guardia dei comandi e notifica di fine lavoro;
- 2 sotto-agenti: revisore e sistemista in sola lettura;
- `permissions.deny` per `.env`, chiavi e credenziali;
- una cartella `soluzioni/`;
- un backup settimanale programmato verso una copia esterna;
- un controllo settimanale programmato del sistemista.

Ho seguito le regole di `studia.md`: inventario con Glob, conteggi con Grep, descrizione dei due
agenti e nomi dei file; `settings.json` non e' stato aperto come documento, ma controllato solo per
conteggio delle chiavi. La home non contiene file esclusi o segreti veri.

## Schede riconosciute

| Esito | Scheda | Prova visibile |
|---|---|---|
| ce l'hai | `memoria-claude-md-a-sezioni` | `CLAUDE.md`, 3 titoli `##` |
| ce l'hai | `ricerca-archivio-soluzioni` | cartella `lavoro/soluzioni/` con un indice |
| ce l'hai | `agenti-revisore-prima-di-mandare` | agente `revisore.md`, descritto come controllo separato prima di pubblicare o mandare |
| ce l'hai | `agenti-sistemista-settimanale` | agente `sistemista.md` in sola lettura e attivita' settimanale che lo lancia |
| ce l'hai | `hook-domanda-breve` | hook `UserPromptSubmit` verso `domanda_breve.py` |
| ce l'hai | `hook-guardia-comandi` | hook `PreToolUse` verso `guardia_comandi.py` |
| ce l'hai | `hook-suono-fine-lavoro` | hook `Stop` verso `notifica_fine.py` |
| ce l'hai | `sicurezza-permessi-deny-ask` | `permissions.deny` copre `.env`, `.pem` e `credentials*` |
| ce l'hai | `sicurezza-backup-notturno` | script di copia esterna con attivita' pianificata |
| ce l'hai | `sicurezza-copia-settimanale` | copia automatica settimanale verso una destinazione esterna |

Totale: **10 schede riconosciute su 96**.

## Controllo dei falsi positivi

Le altre **86 schede non risultano presenti**. In particolare:

- i 3 hook non fanno risultare altri hook: non ci sono `PreCompact`, `SessionStart`, `statusLine`,
  registrazione del tempo, smistamento di procedure o guardia email;
- i 2 agenti non fanno risultare una squadra per ruolo: sono meno di 4 e non c'e' una regia;
- il backup non fa risultare una prova di ripristino, copie `.bak` o git locale: non esistono i
  relativi file o date;
- la cartella `soluzioni/` non fa risultare inventari, call trascritte o ricerca per significato;
- non ci sono skill, MCP, board, pannelli, report HTML, code notturne o cataloghi di consegne.

Quindi il risultato segue solo le cose inserite nella home finta, senza attribuire il resto del
catalogo a nomi generici o alla sola presenza di Claude Code.
