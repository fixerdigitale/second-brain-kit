# Struttura del brain condiviso

```
brain-squadra/
├── CLAUDE.md
├── REGOLE-BASE.md
├── REGISTRO-MODIFICHE.md
├── clienti/<cliente>/SISTEMA.md
├── clienti/<cliente>/procedure/
├── procedure/
├── pipeline/
├── skill/
├── soluzioni/
└── modelli/
```

Ogni nota condivisa apre con:

```
---
visibilita: [tutti]
responsabile: <ruolo>
aggiornato: <AAAA-MM-GG>
---
```

`visibilita` può contenere ruoli o persone autorizzate. La ricerca deve applicare quel campo prima di mostrare contenuti. Se lo strumento di ricerca non sa filtrare, crea indici separati per ruolo. L'assenza del campo non significa «tutti»: significa nota da classificare.

Le procedure comuni stanno in `procedure/`. Le varianti di un cliente stanno in `clienti/<cliente>/procedure/`. Una soluzione tecnica riusabile sta in `soluzioni/`. Ogni cambio importante entra in `REGISTRO-MODIFICHE.md` con data, autore, motivo e ripristino.
