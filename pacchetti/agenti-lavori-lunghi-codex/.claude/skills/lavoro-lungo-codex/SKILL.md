---
name: lavoro-lungo-codex
description: Passa a Codex i lavori oltre circa 15 minuti o su più file. Claude decide, scrive le parti difficili e controlla; ogni correzione usa una sessione nuova.
---

# Lavoro lungo su Codex

## Quando usarla

Se il lavoro richiede oltre circa 15 minuti o tocca più file, prova prima Codex con l'abbonamento ChatGPT. Per un lavoro breve, il brief e il controllo possono costare più dell'esecuzione.

Claude resta responsabile di decisioni, parti difficili e revisione. Codex esegue ciò che il brief ha già reso chiaro.

## Prima del lancio

1. Esegui `codex --version` e `codex login status`.
2. Lo stato deve indicare un accesso con ChatGPT. Se non è chiaro, fermati o dichiara che il piano non è verificato.
3. Scrivi `BRIEF-<lavoro>-<data>-g1.md`: obiettivo, file consentiti e vietati, vincoli, criteri verificabili, test e formato della consegna.
4. Tieni fuori credenziali e dati che non possono passare a un altro fornitore.

## Lancio

Nella cartella del progetto:

```
codex exec --sandbox workspace-write -C <progetto> -o <progetto>/.esito-codex-g1.txt "Leggi BRIEF-<lavoro>-<data>-g1.md. Lavora solo qui. Alla fine scrivi CONSEGNA-g1.md."
```

Non usare `resume`. Ogni giro di correzioni è un nuovo `codex exec`, con un nuovo brief `g2`, `g3` e una nuova consegna. Il brief del giro successivo contiene solo difetti osservati e parti da non cambiare.

## Controllo obbligatorio

- [ ] Leggi consegna e file toccati.
- [ ] Leggi il diff, non solo il riassunto.
- [ ] Spunta ogni criterio con una prova concreta.
- [ ] Esegui test e comandi dichiarati.
- [ ] Guarda a schermo pagine, immagini o uscite visive.
- [ ] Controlla che non siano entrati file o dati inattesi.
- [ ] Cerca nel `rollout-*.jsonl` più recente della cartella `sessions` il solo campo `plan_type`.
- [ ] Se `plan_type` manca o non è riconosciuto, scrivi «piano non verificato».
- [ ] Scrivi cosa resta incompleto o non verificabile.

Il campo `plan_type` è un controllo osservato, non un'interfaccia pubblica garantita. Non aprire o stampare l'intera sessione per fare questo controllo.

Accetta il lavoro solo dopo la checklist. Un'uscita senza errori non dimostra che il risultato sia giusto.
