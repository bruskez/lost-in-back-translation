# Linee guida per il post-editing dei claim italiani

File: `translations/claims_dev_it.csv` (300 claim del dev di SciFact).

Colonne:
- `claim_en`: originale inglese. **Non modificare.**
- `claim_it_draft`: bozza automatica EN→IT. **Non modificare** (serve a misurare quanto hai corretto).
- `claim_it`: **è l'unica colonna da modificare.** Parte uguale alla bozza.
- `note`: annotazioni (refusi dell'originale, acronimi tradotti). Puoi aggiungerne.

## Obiettivo

Il claim italiano deve essere quello che scriverebbe **un italiano competente che riporta
la stessa affermazione**: fedele nel significato, naturale nella forma. Non deve essere
"aiutato" a ritrovare l'evidenza inglese, né reso più difficile.

## Regole

1. **Significato identico.** Stessa polarità (aumenta/riduce, è/non è), stessi soggetti,
   stessa forza ("può", "spesso", "esclusivamente"). È la regola più importante: un'inversione
   di significato cambia l'etichetta SUPPORT/CONTRADICT.
2. **Numeri e unità invariati** nel valore. Si usa la convenzione italiana dove è naturale
   (5%, 1000, 5 mmol/L).
3. **Acronimi come nell'originale**, senza scioglierli se l'originale non li scioglie
   (scioglierli aggiungerebbe parole che aiutano il retrieval).
   Eccezione: acronimi con una forma italiana standard e diffusa (CRP→PCR, COPD→BPCO,
   SLE→LES, AMI→IMA, MRI→RM). Segnalali nella colonna `note`.
4. **Nomi di geni, proteine, specie, farmaci**: invariati (ADAR1, Saccharomyces cerevisiae)
   oppure nella forma italiana standard per i farmaci (aspirina, ivermectina).
5. **Terminologia medica italiana corretta** (es. "tumore al seno", "infarto miocardico",
   "insufficienza renale"). Se un termine tecnico in italiano si usa normalmente in inglese,
   lascialo in inglese (es. "open access", "late gadolinium enhancement").
6. **Refusi dell'originale**: traduci il significato inteso e annotalo in `note`.
7. **Non aggiungere né togliere informazioni**, nemmeno se l'originale è poco chiaro.

## Come lavorare

- Apri il CSV con un editor che salvi in **UTF-8** (VS Code va benissimo; con Excel usa
  "Salva come → CSV UTF-8", altrimenti le lettere accentate si rovinano).
- Correggi solo `claim_it`. Se la bozza va bene, lasciala com'è: anche "nessuna correzione" è un dato.
- Alla fine lancia `python main.py translation-report` per controllare il file
  e vedere quanti claim hai modificato.

## Da dichiarare nel paper

La bozza EN→IT è stata generata con Claude (Anthropic, modello Claude Opus 5.5) e
rivista interamente da un madrelingua italiano. La ritraduzione IT→EN usa un sistema
diverso (OPUS-MT, Helsinki-NLP/opus-mt-it-en) per evitare il bias del giro di andata e ritorno.
