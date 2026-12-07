---
componente: "06"
slug: hook
titolo: "Hook"
gradino: "4 · Non rifare"
---

# 06 · Hook

🇬🇧 [English](../en/componenti/06-hook.md)

**In una riga.** Aggiunge un controllo automatico a un evento di Claude,
senza sostituire hook, statusline o plugin già presenti.

## A cosa serve

Un **hook** è uno script che parte quando avviene un evento, per esempio prima di un comando.
Può mostrare lo stato, ricordare una procedura o fermare un'azione rischiosa.
Una **statusline** è la riga informativa visibile nell'interfaccia di Claude Code.
Ogni hook ha uno scopo, una prova positiva, una prova negativa e un modo per essere tolto.

## Segni che ce l'hai

Segui le [regole ferme di AUDIT.md](../AUDIT.md): non leggere `settings.json` o `~/.claude.json`.

- Con il kit: `python3 <repo>/plugin/second-brain/scripts/config_claude.py nomi`.
- Senza il kit, chiedi solo i nomi degli eventi configurati.
- **Mac e Linux.** `find ~/.claude/hooks -maxdepth 1 -type f 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\hooks -File`.
- Conta i file senza stampare comandi o valori delle impostazioni.

| Livello | Criterio |
|---|---|
| 0 | nessuno |
| 1 | 1 hook |
| 2 | hook di sicurezza o di contesto (per esempio `PreToolUse`, `SessionStart`, `PreCompact`) |
| 3 | 2 più test o un registro di cosa hanno fermato |

## Prerequisiti

- Contesto stabile: [01 · Contesto](01-contesto.md).
- Copie datate: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Un comportamento osservato da correggere.
- Python 3 per i pacchetti che lo dichiarano.

## Quando non ti serve

- Se Claude rispetta già la regola, un hook aggiunge manutenzione.
- Senza una procedura scritta, lo smistatore non sa cosa richiamare.
- Se le sessioni sono corte, gli hook di compressione non servono.
- Se statusline o plugin fanno già il lavoro, tieni il tuo.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Hook tuoi | Un solo evento nuovo, con caso positivo e negativo | hook e ordine esistenti |
| Una statusline | Tieni la tua se mostra già ciò che serve | script e configurazione |
| Hook arrivati con un plugin | Tieni il plugin; conta l'hook a parte e aggiungi solo ciò che manca | plugin e aggiornamenti |
| Permessi `deny` | Hook solo per spiegare l'alternativa; il blocco semplice resta nei permessi | regole `deny` |
| Script di avvio | `SessionStart` solo se manca lo stato corrente | script esistenti |
| Procedure scritte | Uno smistatore che le suggerisce, se il richiamo viene dimenticato | procedure |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Variante sicurezza: guardia comandi (20 minuti).**

1. Apri il [LEGGIMI della guardia](../../pacchetti/hook-guardia-comandi/LEGGIMI.md).
2. Mostra `~/.claude/hooks/guardia_comandi.py`, `regole_comandi.json` e il blocco per `settings.json`.
3. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Copia e prova le regole solo con i comandi del LEGGIMI.

**Variante contesto: stato iniziale (10 minuti).**

5. Apri il [LEGGIMI dello stato](../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md).
6. Mostra `~/.claude/hooks/stato_inizio.py`, `stato_file.txt` e il blocco `SessionStart`.
7. Crea copie datate, mostra differenze e aspetta il sì; unisci senza sostituire gli hook presenti.
8. Prova con i comandi del LEGGIMI.

**Variante interfaccia: statusline (5 minuti).**

9. Apri il [LEGGIMI della statusline](../../pacchetti/hook-statusline-contesto/LEGGIMI.md).
10. Mostra `~/.claude/statusline.py` e la chiave `statusLine` proposta.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Copia e prova solo come indica il LEGGIMI; se una statusline esiste, tieni la sua.

## Prova

- Esegui il caso positivo scritto nel LEGGIMI scelto.
- Esegui un caso che non deve attivare l'hook: deve restare invariato.
- La guardia blocca il comando di test e spiega l'alternativa senza eseguirlo.
- Il controllo dei nomi deve mostrare gli hook precedenti e quello nuovo.

## Come tornare indietro

- Togli soltanto il blocco o la chiave aggiunta.
- Togli i suoi file come indica il LEGGIMI.
- Se l'unione ha creato problemi, ripristina la copia datata.
- Hook, statusline e plugin precedenti restano attivi.

## Schede e pacchetti del kit

- [Guardia comandi](../../catalogo/automazioni/hook-guardia-comandi.md) · [pacchetto](../../pacchetti/hook-guardia-comandi/LEGGIMI.md)
- [Stato iniziale](../../catalogo/automazioni/hook-stato-a-inizio-sessione.md) · [pacchetto](../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md)
- [Riga di stato](../../catalogo/automazioni/hook-statusline-contesto.md) · [pacchetto](../../pacchetti/hook-statusline-contesto/LEGGIMI.md)

