# ADR-0005 · Indizio minimo e vocabolario personale

**Stato:** accettata

## Contesto

La prima versione del progetto (marzo 2026) prevedeva che un modello linguistico estraesse dalla conversazione tre parole-chiave e le sussurrasse. Due problemi:

1. un modello da 1 miliardo di parametri non distingue in modo affidabile cosa conta in una conversazione;
2. se il modello indovina male un nome proprio, l'indizio sbagliato fa più danno che nessun indizio.

La letteratura sull'anomia indica che gli indizi fonologici (il suono iniziale) aiutano in tutti i profili, mentre quelli semantici aiutano solo in alcuni ([Python et al., 2021](https://doi.org/10.3389/fnhum.2021.747391)). L'indizio di categoria si appoggia invece al classico effetto del richiamo guidato ([Tulving e Pearlstone, 1966](https://doi.org/10.1016/S0022-5371(66)80048-8)).

## Decisione

Scala a quattro livelli, salita solo se il blocco continua:

1. eco dell'ultimo frammento detto;
2. categoria;
3. suono iniziale;
4. parola intera.

La parola intera, e quindi anche il suo suono iniziale, arriva **solo dal vocabolario personale** inserito dalla persona e dalla famiglia. Il modello linguistico, se usato, può proporre al massimo una categoria.

## Conseguenze

- Il valore dipende dalla cura del vocabolario personale. Serve un modo semplice per costruirlo e aggiornarlo, anche da parte dei familiari.
- Il livello 1 funziona senza vocabolario e senza modello linguistico: è la prima cosa da implementare.
- Ordine, ritardi e tipo di indizi sono **ipotesi** da co-progettare con gli utenti (H-06).
