# Ipotesi aperte

Le cose che crediamo ma non abbiamo dimostrato. Ognuna dice come si verifica.

*La numerazione H-nn è nuova e non coincide con quella dei documenti interni di marzo 2026.*

| ID | Ipotesi | Come si verifica | Stato |
| --- | --- | --- | --- |
| H-01 | Whisper *base* o *small* con encoder Core ML trascrive il parlato anziano italiano con errore accettabile e latenza sotto 1 s su un iPhone di qualche anno fa | Banco di prova su iPhone; errore sulle parole misurato su un corpus di parlato anziano | Aperta |
| H-02 | Le soglie del rilevatore (0,8 / 1,5 s; 0,25 / 0,45 / 0,75) sono un punto di partenza ragionevole | Calibrazione su parlato reale con blocchi annotati; precisione prima del richiamo | Aperta |
| H-03 | Un indizio entro ~1,5 s dall'inizio del silenzio arriva prima che l'interlocutore intervenga | Osservazione di conversazioni reali con persone con Parkinson o MCI | Aperta |
| H-04 | Un riconoscimento del parlante leggero (iscrizione di ~30 s, modello < 10 MB) basta a ignorare le pause dell'interlocutore | Prototipo e test su conversazioni a due voci | Aperta |
| H-05 | Un modello linguistico con licenza Apache-2.0 sotto i 2 miliardi di parametri propone categorie utili in italiano | Valutazione su un insieme di contesti sintetici con categorie attese | Aperta |
| H-06 | L'ordine eco → categoria → suono iniziale → parola, con i ritardi di riferimento, è quello che aiuta di più e disturba di meno | Co-progettazione con utenti, caregiver e logopedista; confronto tra ordini | Aperta |
| H-07 | Ricevere indizi minimi invece della parola intera preserva meglio, nel tempo, l'autonomia o la fiducia nel conversare | Studio con un gruppo di controllo; fuori dalla portata delle prime fasi | Aperta, a lungo termine |
| H-08 | Scorciatoie di attivazione contestuali (cuffia specifica, luoghi abituali) sono gradite e non inquietanti | Co-progettazione | Aperta |
| H-09 | Un'approssimazione semplice della prima sillaba basta come indizio fonologico in italiano | Confronto con una sillabazione vera su un elenco di nomi propri; parere di un logopedista | Aperta |
| H-10 | Un ausilio alla conversazione rivolto a persone con una diagnosi resta fuori dall'MDR se la destinazione d'uso dichiarata è il benessere | Parere di un esperto regolatorio, alla luce della MDCG 2019-11 rev. 1 | Aperta |
| H-11 | Trascrivere in memoria, senza salvare, la voce di interlocutori presenti è lecito con un'informativa e un'attivazione visibile | Parere legale | Aperta |
| H-12 | Le persone con MCI nell'UE sono nell'ordine di 15–20 milioni, più le persone con Parkinson | Fonte epidemiologica europea sopra i 65 anni; fonte primaria sul Parkinson | Aperta |
| H-14 | whisper.cpp sull'italiano omette i riempitivi («ehm», «insomma») e le ripetizioni, togliendo segnali al rilevatore; un canale acustico (VAD, prolungamenti, disfluenze) compensa | Confronto tra trascrizione standard, prompt con riempitivi e trascrizione manuale su audio con disfluenze; poi un canale acustico come in Echo | Aperta |
| H-15 | Un modello di previsione del turno (tipo Voice Activity Projection) distingue la pausa di esitazione dalla cessione del turno meglio delle regole lessicali | Prova su conversazioni a due voci; serve un modello o dati per l'italiano | Aperta |
| H-13 | Il ciclo di ritiro del consenso (cancellazione e nuovo fine-tuning dal modello base) si può ripetere di routine su una sola workstation | Misura dei tempi su dati sintetici | Aperta |
