# Error codebook (manual error analysis, phase 4)

## Design

101 failures: 61 retrieval failures (the first gold abstract is below rank 3 for
translate-then-BM25 `bm25_it2en` and/or for mE5 on the Italian claim `me5_it`; all of them) and
40 verification failures of the Italian pipeline (translate-then-BM25 top-3 + DeBERTa; a seeded
random sample of 25 `verifier_error` and 15 `spurious_evidence` claims).

The causes of a failure are **not mutually exclusive**: for example the translation can lose a
term *and* BM25 can already fail on the English claim. Forcing one category per case would
invent a precision that the data do not have. Each case therefore gets a **set of causes**
from two sources:

* **facts**, computed by `xfc.analysis.errors.FACTS` from the claim features and the system
  outputs (deterministic and reproducible, no judgement);
* **answers** `y` / `n` / `?` of a human annotator to one or two short reading questions
  (`xfc.analysis.errors.QUESTIONS`, 117 in total), asked only where reading is needed.

`?` ("cannot decide") is a valid answer: it is counted and reported, never turned into y or n.
There is a single annotator (a non-native English speaker): the questions are in Italian, the
annotator's language, and the main translation question compares the back-translation with
the annotator's own post-edited Italian claim. Both are limitations stated in the paper.
Output: `annotations/error_annotation.csv` (column `causes`), `results/analysis/error_causes.csv`,
`results/analysis/annotation_status.json`.

## Facts (computed)

| Cause | Error type | Rule |
|---|---|---|
| `mt_lost_shared_term` | retrieval | `bm25_it2en` fails and the back-translation lost a term the English claim shares with the gold abstract |
| `vocabulary_mismatch_in_en` | retrieval | BM25 fails on the original English claim too |
| `acronym_translated` | retrieval | the Italian claim uses an Italian acronym (CRP -> PCR) |
| `dense_only_failure` | retrieval | `me5_it` fails while `bm25_it2en` succeeds |
| `polarity_flip` | verification | with gold evidence the verifier says SUPPORT for CONTRADICT or vice versa |
| `evidence_missed_as_nei` | verification | with gold evidence the verifier says NEI for a SUPPORT/CONTRADICT claim |
| `negation`, `number` | verification | the claim contains a negation / a number |
| `rationale_truncated` | verification | the rationale sentence is beyond the 512-token input of the verifier |
| `spurious_evidence` | verification | NEI claim decided as SUPPORT/CONTRADICT by a retrieved abstract |

## Questions (human)

| Question id | Asked when | Cause if | Cause |
|---|---|---|---|
| `q_mt_meaning` | `bm25_it2en` fails (36 cases) | `n` | `mt_meaning_changed`: the back-translation changed the meaning of the Italian claim |
| `q_me5_topic` | `me5_it` fails (41 cases) | `y` | `dense_on_topic_wrong_doc`: mE5 put first an on-topic abstract that is not the evidence (semantic drift) |
| `q_rationale_explicit` | verification, SUPPORT/CONTRADICT claim (17) | `n` | `implicit_evidence`: the evidence needs a step of domain inference |
| `q_decider_is_evidence` | verification, NEI claim (23) | `y` | `label_questionable`: the abstract that decided the verdict does seem to contain evidence |

## Come rispondere (guida per l'annotatore)

Il file da compilare è `annotations/error_annotation.md`. Dopo `->` scrivi `y`, `n` oppure `?`
(vanno bene anche `si` e `no`). La riga `nota:` è facoltativa ma utile per gli esempi del paper.
Poi lancia `python main.py analysis`: le risposte vengono conservate; se una risposta non
è valida lo script si ferma e dice quale.

* **`q_mt_meaning`**: confronta `IT->EN` con il **tuo** claim italiano `IT`, non con l'inglese
  originale. Rispondi `y` se il significato è lo stesso anche se le parole sono diverse
  (es. "Autophagia decreases in elderly organisms" per "L'autofagia diminuisce negli organismi
  anziani" = `y`: le parole cambiano, il significato no). Rispondi `n` se cambia qualcosa che
  conta: un termine sbagliato o inventato ("homoamylase" per "omocisteina"), una relazione
  invertita, un numero diverso.
* **`q_me5_topic`**: leggi solo il titolo `mE5 top-1`. `y` se parla della stessa malattia,
  molecola o processo del claim, anche se non è l'abstract giusto; `n` se è un altro argomento.
* **`q_rationale_explicit`**: leggi `EVIDENZA`. `y` se la frase dice direttamente ciò che il
  claim afferma o nega; `n` se serve un passaggio in più (un calcolo, un sinonimo tecnico, una
  conoscenza medica). Esempio: claim "1000 portatori nel Regno Unito", evidenza "493 per milione"
  = `n` (serve moltiplicare per la popolazione).
* **`q_decider_is_evidence`**: il claim è NEI (per SciFact l'evidenza non c'è). Leggi
  `ABSTRACT DECISIVO`: `y` se secondo te contiene davvero una prova a favore o contro il claim
  (allora l'etichetta NEI è discutibile); `n` se parla dello stesso argomento ma non prova nulla.
* Se non capisci bene l'inglese di una frase o non sei sicuro: `?`. È meglio un `?` onesto di
  un `y`/`n` tirato a indovinare.
