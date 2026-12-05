# 01 · Visione

## Per chi

- **Persone con malattia di Parkinson o con decadimento cognitivo lieve (MCI)** che si bloccano mentre parlano o cercano una parola, un nome, il filo del discorso.
- **Familiari e caregiver**, che vivono quei blocchi dall'altra parte della conversazione.
- **Logopedisti, neuropsicologi, fisioterapisti e organizzazioni di cura** che lavorano con queste persone.

Si parte dall'italiano. La pipeline è pensata perché altri possano aggiungere la propria lingua.

## Una scena

A cena, Anna racconta la mattina al mercato. «E lì ho incontrato… come si chiama… il…». Passa un secondo, poi due. Nella cuffia sente, a bassa voce: «il vicino». Ancora niente. Dopo un attimo: «Ma…». «Mario! Ho incontrato Mario, e mi ha detto che…».

Nessuno a tavola ha sentito niente. Anna ha ritrovato la parola da sola.

## Cosa è

- Un **assistente alla conversazione**: interviene solo quando rileva un blocco, e solo con il minimo necessario.
- Un sistema **locale**: il telefono ascolta, trascrive e decide senza connessione.
- Uno **strumento co-progettato**: tipi di indizio, voce, volume e tempi si decidono con le persone che lo useranno.

## Cosa non è

- **Non è un registratore.** L'audio non viene salvato. Il testo trascritto resta in un buffer di pochi minuti, in memoria, poi sparisce.
- **Non è un sistema di diagnosi o di monitoraggio.** Non misura il declino, non produce punteggi clinici, non manda report a nessuno. I biomarcatori vocali sono un campo di ricerca serio ma fuori dal perimetro di questo progetto ([ADR-0002](decisioni/ADR-0002-benessere-non-diagnosi.md)).
- **Non è un suggeritore di frasi.** Non completa i discorsi e non parla al posto della persona.
- **Non è un prodotto chiuso.** Codice, modelli addestrati, file hardware e formato dei dati saranno pubblici.

## Perché il minimo indizio

Le soluzioni che danno subito la risposta completa sono comode ma sostituiscono la persona. Un indizio parziale lascia a lei il recupero, e il recupero riuscito è un'esperienza diversa dall'essere imboccati. Che questo abbia anche un effetto nel tempo è un'**ipotesi da verificare** ([H-07](../research/ipotesi-aperte.md)), non una promessa.

Il fondamento teorico è in [`research/01-fondamenti-cognitivi.md`](../research/01-fondamenti-cognitivi.md).

## Il percorso

1. **App iPhone**: rilevamento del blocco della parola e indizi audio, tutto sul dispositivo.
2. **Formato dati con consenso revocabile**: le registrazioni dei partecipanti alla ricerca portano con sé le condizioni d'uso, e il ritiro si applica anche ai modelli.
3. **Satellite indossabile**: microfono, sensore di movimento e vibrazione via Bluetooth. Sull'indossabile non gira nessun modello: i calcoli restano sul telefono ([ADR-0007](decisioni/ADR-0007-indossabile-satellite.md)).
4. **Moduli successivi**, solo dopo che i primi tre funzionano: per esempio il freezing della marcia nel Parkinson, che pone problemi di sicurezza diversi ([`05-rischi.md`](05-rischi.md)).
