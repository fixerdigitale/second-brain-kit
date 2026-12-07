---
componente: "05"
slug: skill-e-pipeline
titolo: "Skill e pipeline"
gradino: "4 · Non rifare"
---

# 05 · Skill e pipeline

🇬🇧 [English](../en/componenti/05-skill-e-pipeline.md)

**In una riga.** Trasforma un lavoro già ripetuto in una procedura richiamabile,
senza cancellare prompt, comandi o procedure che funzionano.

## A cosa serve

Una **skill** è un pacchetto di istruzioni che l'assistente apre quando riconosce un lavoro.
Una **pipeline** è la sequenza scritta di passi, controlli, responsabilità e approvazioni.
Un comando slash è una scorciatoia come `/nome` che richiama un prompt.
Lo storico delle correzioni evita di ripetere gli stessi errori.

## Segni che ce l'hai

Chiedi il permesso di contare file e date.

- **Mac e Linux.** `find ~/.claude/skills .claude/skills ~/.claude/commands -type f 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\skills,.claude\skills,$HOME\.claude\commands -Recurse -File`.
- Conta separatamente skill personali, comandi slash e plugin di terzi.
- Non aprire impostazioni o file con credenziali.

| Livello | Criterio |
|---|---|
| 0 | nessuna |
| 1 | 1-2 skill o prompt salvati |
| 2 | skill per almeno 2 lavori ricorrenti, toccate negli ultimi 90 giorni |
| 3 | 2 più uno storico delle correzioni o un registro d'uso |

## Prerequisiti

- Contesto stabile: [01 · Contesto](01-contesto.md).
- Memoria delle correzioni: [02 · Memoria](02-memoria.md).
- Un lavoro già svolto dall'inizio alla fine.
- Scansione e sì separato per skill o plugin di terzi.

## Quando non ti serve

- Una pipeline non serve per un compito unico o ancora sconosciuto.
- Una bozza mai provata non va trasformata in skill.
- Una nuova skill non serve se il comando slash o il prompt attuale dà già il risultato giusto.
- Una roadmap è eccessiva per un lavoro breve senza dipendenze.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Comandi slash in `~/.claude/commands` | Un registro d'uso o una pipeline dietro al comando più utile | comandi esistenti |
| Prompt salvati in un file | Trasforma solo quello già provato in una skill | file e prompt originali |
| Skill o plugin di terzi | Tieni il tuo se funziona; aggiungi scansione, provenienza e prova | pacchetto installato |
| Progetti o GPT personalizzati | Una pipeline locale solo per file e controlli che vivono sul computer | istruzioni online |
| Skill personali | Storico delle correzioni e prova a secco | skill che funzionano |
| Checklist in Notion | Un richiamo dalla skill, se Claude raggiunge la checklist | database e vista |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: prima pipeline (20-30 minuti).**

1. Leggi la [guida](../../pacchetti/skill-pipeline-di-lavoro/GUIDA.md) e il
   [LEGGIMI](../../pacchetti/skill-pipeline-di-lavoro/LEGGIMI.md).
2. Mostra `~/.claude/skills/crea-pipeline/`, `~/.claude/skills/pipeline-lavoro/`,
   `<lavoro>/pipeline/INDICE.md` e `registro_pipeline.py`.
3. Mostra anche `<lavoro>/.claude/skills/pipeline-<nome>/SKILL.md`, che nascerà dopo le domande.
4. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
5. Copia il pacchetto e svolgi la prova con i soli comandi del LEGGIMI.

**Variante: roadmap (5-10 minuti di sessione per una roadmap media).**

6. Apri il [LEGGIMI della roadmap](../../pacchetti/skill-roadmap-lavoro/LEGGIMI.md).
7. Mostra `~/.claude/skills/roadmap-lavoro/` e `<progetto>/ROADMAP.md`.
8. Crea copie datate, mostra differenze e aspetta il sì prima di scrivere.
9. Prova su una richiesta finta con la frase del LEGGIMI.

**Variante: skill di terzi (circa 20 minuti la prima volta, poi un minuto a controllo).**

10. Apri il [LEGGIMI cerca-strumento](../../pacchetti/skill-cerca-strumento/LEGGIMI.md) e la
    [scheda di scansione](../../catalogo/sicurezza/sicurezza-scan-prima-di-installare.md).
11. Mostra provenienza, file, permessi e differenze; aspetta un sì separato.
12. Installa solo seguendo il LEGGIMI o la scheda del catalogo, poi prova su dati finti.

## Prova

- Chiedi il lavoro scelto con parole normali.
- Claude deve aprire la skill corretta, mostrare i passi e fermarsi ai punti di approvazione.
- Una correzione deve finire nello storico del passo pertinente.
- Un prompt, comando o GPT precedente deve continuare a funzionare.

## Come tornare indietro

- Togli solo le cartelle della nuova skill o ripristina le copie datate.
- Lascia pipeline create, prompt e comandi precedenti finché la persona non decide.
- Togli il richiamo aggiunto al `CLAUDE.md`.
- Ferma solo l'eventuale attività collegata.

## Schede e pacchetti del kit

- [Pipeline di lavoro](../../catalogo/skill/skill-pipeline-di-lavoro.md) · [LEGGIMI](../../pacchetti/skill-pipeline-di-lavoro/LEGGIMI.md) · [guida](../../pacchetti/skill-pipeline-di-lavoro/GUIDA.md)
- [Roadmap lavoro](../../catalogo/skill/skill-roadmap-lavoro.md) · [pacchetto](../../pacchetti/skill-roadmap-lavoro/LEGGIMI.md)
- [Cerca strumento](../../catalogo/skill/skill-cerca-strumento.md) · [pacchetto](../../pacchetti/skill-cerca-strumento/LEGGIMI.md)

