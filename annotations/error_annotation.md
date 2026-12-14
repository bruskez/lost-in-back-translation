# Foglio di annotazione degli errori

Per ogni domanda scrivi dopo la freccia `->` una sola risposta: `y` (sì), `n` (no) oppure `?`
(non riesco a decidere: è una risposta valida e viene contata). La riga `nota:` è facoltativa.
Non modificare nient'altro. Guida: `annotations/ERROR_CODEBOOK.md`.
Poi lancia `python main.py analysis`: le risposte vengono lette e conservate.


### retrieval 3

- IT     : Il progetto 1000 Genomi permette di mappare la variazione della sequenza genetica costituita da
  varianti rare con effetti di penetranza maggiori rispetto alle varianti comuni.
- IT->EN : The 1000 Genomi project allows to map the variation of the genetic sequence consisting of rare
  variants with more penetrating effects than the common variants.
- EN     : 1,000 genomes project enables mapping of genetic sequence variation consisting of rare variants
  with larger penetrance effects than common variants.
- abstract gold: Rare Variants Create Synthetic Genome-Wide Associations
- mE5 top-1    : A fine-scale map of recombination rates and hotspots across the human genome.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 3, mE5 it 9

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota: Il claim riguarda varianti genetiche rare e penetranza nel progetto 1000 Genomi; il titolo top-1 parla di tassi e hotspot di ricombinazione nel genoma umano.

### retrieval 48

- IT     : Nel Regno Unito ci sono in totale 1000 portatori asintomatici dell'infezione da vCJD.
- IT->EN : In the UK there are a total of 1000 asymptomatic carriers of vCJD infection.
- EN     : A total of 1,000 people in the UK are asymptomatic carriers of vCJD infection.
- abstract gold: Prevalent abnormal prion protein in human appendixes after bovine spongiform encephalopathy
  epizootic: large scale survey
- mE5 top-1    : Lack of evidence of transfusion transmission of Creutzfeldt-Jakob disease in a US
  surveillance study.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 27

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 54

- IT     : L'attivazione della proteina chinasi attivata da AMP (AMPK) aumenta la fibrosi polmonare legata
  all'infiammazione.
- IT->EN : Activation of AMP (AMPK) activated protein kinase increases pulmonary fibrosis linked to
  inflammation.
- EN     : AMP-activated protein kinase (AMPK) activation increases inflammation-related fibrosis in the
  lungs.
- abstract gold: Metformin reverses established lung fibrosis in a bleomycin model
- mE5 top-1    : Metformin reverses established lung fibrosis in a bleomycin model
- rango dell'abstract gold: BM25 en 1, BM25 it2en 4, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 133

- IT     : La formazione degli invadopodi è innescata dalla produzione localizzata di
  fosfatidilinositolo-3,4-bisfosfato e dall'attivazione della tirosin-chinasi non recettoriale Src.
- IT->EN : The formation of invapode is triggered by localised production of phosphatidilinositol
  dibisphosphate and activation of non-receptoral thiasin-kinase Src.
- EN     : Assembly of invadopodia is triggered by focal generation of phosphatidylinositol-3,4-biphosphate
  and the activation of the nonreceptor tyrosine kinase Src.
- abstract gold: Sequential signals toward podosome formation in NIH-src cells
- mE5 top-1    : Sequential signals toward podosome formation in NIH-src cells
- rango dell'abstract gold: BM25 en 2, BM25 it2en 15, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
nota: La ritraduzione ha "invapode" (invece di invadopodia), "phosphatidilinositol dibisphosphate" (manca il "3,4-" / "bis-") e "thiasin-kinase" (refuso per tyrosine kinase).

### retrieval 148

- IT     : L'autofagia diminuisce negli organismi anziani.
- IT->EN : Autophagia decreases in elderly organisms.
- EN     : Autophagy declines in aged organisms.
- abstract gold: Restoration of chaperone-mediated autophagy in aging liver improves cellular maintenance and
  hepatic function
- mE5 top-1    : Restoration of chaperone-mediated autophagy in aging liver improves cellular maintenance and
  hepatic function
- rango dell'abstract gold: BM25 en 1, BM25 it2en 6, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 183

- IT     : Le cellule del midollo osseo contribuiscono ai compartimenti macrofagici dell'adulto.
- IT->EN : Bone marrow cells contribute to the adult's macrofagic compartments.
- EN     : Bone marrow cells contribute to adult macrophage compartments.
- abstract gold: Tissue-resident macrophages self-maintain locally throughout adult life with minimal
  contribution from circulating monocytes.
- mE5 top-1    : Matrix-embedded osteocytes regulate mobilization of hematopoietic stem/progenitor cells.
- rango dell'abstract gold: BM25 en 2, BM25 it2en 43, mE5 it 11

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota: Il claim parla di macrofagi dell'adulto e cellule del midollo osseo; il top-1 parla di osteociti e mobilizzazione di cellule staminali/progenitrici ematopoietiche.

### retrieval 185

- IT     : Lo sviluppo del tumore al seno è determinato esclusivamente da fattori genetici.
- IT->EN : The development of breast cancer is determined solely by genetic factors.
- EN     : Breast cancer development is determined exclusively by genetic factors.
- abstract gold: Gene–environment interactions in 7610 women with breast cancer: prospective evidence from the
  Million Women Study
- mE5 top-1    : Evolution of metastasis revealed by mutational landscapes of chemically induced skin cancers
- rango dell'abstract gold: BM25 en 3, BM25 it2en 4, mE5 it oltre 100

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 212

- IT     : La CR è associata a un'età di metilazione più alta.
- IT->EN : CR is associated with a higher methylation age.
- EN     : CR is associated with higher methylation age.
- abstract gold: Caloric restriction delays age-related methylation drift
- mE5 top-1    : Diverse interventions that extend mouse lifespan suppress shared age-associated epigenetic
  changes at critical gene regulatory regions
- rango dell'abstract gold: BM25 en 9, BM25 it2en 9, mE5 it 24

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 239

- IT     : L'invecchiamento cellulare è strettamente legato a un aspetto più vecchio.
- IT->EN : Cell aging is closely linked to an older aspect.
- EN     : Cellular aging closely links to an older appearance.
- abstract gold: Perceived age as clinically useful biomarker of ageing: cohort study.
- mE5 top-1    : The Hallmarks of Aging
- rango dell'abstract gold: BM25 en 12, BM25 it2en 9, mE5 it 53

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 261

- IT     : L'esercizio aerobico cronico modifica la funzione endoteliale, migliorando i meccanismi di
  vasodilatazione mediati dall'NO.
- IT->EN : Chronic aerobic exercise changes endothelial function, improving vasodilation mechanisms mediated
  by the NO.
- EN     : Chronic aerobic exercise alters endothelial function, improving vasodilating mechanisms mediated by
  NO.
- abstract gold: Vasodilator responses of coronary resistance arteries of exercise-trained pigs. ||
  Endothelium-mediated relaxation of porcine collateral-dependent arterioles is improved by exercise training.
- mE5 top-1    : Moderate regular exercise increases basal production of nitric oxide in elderly women.
- rango dell'abstract gold: BM25 en 4, BM25 it2en 4, mE5 it 2

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 295

- IT     : Il dialogo tra cellule dendritiche (DC) e cellule linfoidi innate (ILC) è importante nella
  regolazione dell'omeostasi intestinale.
- IT->EN : Dialogue between dendritic cells (DCs) and innate lymphoid cells (ILCs) is important in regulating
  intestinal homeostasis.
- EN     : Crosstalk between dendritic cells (DCs) and innate lymphoid cells (ILCs) is important in the
  regulation of intestinal homeostasis.
- abstract gold: The Transcription Factor T-bet Regulates Intestinal Inflammation Mediated by Interleukin-7
  Receptor+ Innate Lymphoid Cells
- mE5 top-1    : Interleukin-12 and -23 Control Plasticity of CD127(+) Group 1 and Group 3 Innate Lymphoid
  Cells in the Intestinal Lamina Propria.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 4

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 314

- IT     : La deaminazione della citidina in uridina sul filamento negativo del DNA virale provoca mutazioni
  catastrofiche da G ad A nel genoma virale.
- IT->EN : Deamination of cytidine in urinidine on the negative strand of viral DNA causes catastrophic
  mutations from G to A in the viral genome.
- EN     : Deamination of cytidine to uridine on the minus strand of viral DNA results in catastrophic G-to-A
  mutations in the viral genome.
- abstract gold: Broad antiretroviral defence by human APOBEC3G through lethal editing of nascent reverse
  transcripts
- mE5 top-1    : The cytidine deaminase CEM15 induces hypermutation in newly synthesized HIV-1 DNA
- rango dell'abstract gold: BM25 en 3, BM25 it2en 3, mE5 it 14

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 380

- IT     : Una maggiore produzione precoce di chemochine infiammatorie migliora il controllo virale nel
  polmone.
- IT->EN : Increased early production of inflammatory chemokines improves viral control in the lung.
- EN     : Enhanced early production of inflammatory chemokines improves viral control in the lung.
- abstract gold: Memory CD4+ T cells induce innate responses independently of pathogen
- mE5 top-1    : Strong association between respiratory viral infection early after hematopoietic stem cell
  transplantation and the development of life-threatening acute and chronic alloimmune lung syndromes.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 7

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 385

- IT     : Gli agenti modulatori epigenetici (EMA) modulano la risposta immunitaria antitumorale in un modello
  sperimentale di cancro.
- IT->EN : Epigenetic modulators (EMA) modulate the anticancer immune response in an experimental cancer
  model.
- EN     : Epigenetic modulating agents (EMAs) modulate antitumor immune response in a cancer model system.
- abstract gold: Epigenetic Therapy Ties MYC Depletion to Reversing Immune Evasion and Treating Lung Cancer
- mE5 top-1    : Augmenting Antitumor Immune Responses with Epigenetic Modifying Agents
- rango dell'abstract gold: BM25 en 5, BM25 it2en 4, mE5 it 39

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 415

- IT     : Le donne portatrici dell'allele E4 dell'apolipoproteina E (APOE4) hanno un rischio maggiore di
  demenza.
- IT->EN : Women carrying the E4 allele of apolipoprotein E (APOE4) are at increased risk of dementia.
- EN     : Female carriers of the Apolipoprotein E4 (APOE4) allele have increased risk for dementia.
- abstract gold: Reproductive period and risk of dementia in postmenopausal women.
- mE5 top-1    : Effects of Age, Sex, and Ethnicity on the Association Between Apolipoprotein E Genotype and
  Alzheimer Disease: A Meta-analysis
- rango dell'abstract gold: BM25 en 6, BM25 it2en 7, mE5 it 10

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 431

- IT     : L'attivazione di FoxO3a nella morte neuronale è mediata dalle specie reattive dell'ossigeno (ROS).
- IT->EN : Activation of FoxO3a in neuronal death is mediated by reactive oxygen species (ROS).
- EN     : FoxO3a activation in neuronal death is mediated by reactive oxygen species (ROS).
- abstract gold: Stress-dependent regulation of FOXO transcription factors by the SIRT1 deacetylase.
- mE5 top-1    : Transcriptional regulation of neuronal genes and its effect on neural functions: expression
  and function of forkhead transcription factors in neurons.
- rango dell'abstract gold: BM25 en oltre 100, BM25 it2en oltre 100, mE5 it 2

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 436

- IT     : Gli istoni liberi vengono degradati da un meccanismo dipendente da Rad53 una volta che il DNA è
  stato replicato.
- IT->EN : Free histones are degraded by a Rad53-dependent mechanism once DNA has been replicated.
- EN     : Free histones are degraded by a Rad53-dependent mechanism once DNA has been replicated.
- abstract gold: Histone levels are regulated by phosphorylation and ubiquitylation dependent proteolysis
- mE5 top-1    : Mammalian RAD52 Functions in Break-Induced Replication Repair of Collapsed DNA Replication
  Forks
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 10

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 452

- IT     : L'espressione genica non varia in modo apprezzabile tra cellule geneticamente identiche.
- IT->EN : Gene expression does not vary significantly between genetically identical cells.
- EN     : Gene expression does not vary appreciably across genetically identical cells.
- abstract gold: Nature, Nurture, or Chance: Stochastic Gene Expression and Its Consequences || Memory and
  Modularity in Cell-Fate Decision Making
- mE5 top-1    : Chromatin structure and gene expression programs of human embryonic and induced pluripotent
  stem cells.
- rango dell'abstract gold: BM25 en 77, BM25 it2en 41, mE5 it 3

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 475

- IT     : La glicolisi è una delle principali vie del metabolismo del glucosio nelle cellule.
- IT->EN : Glycolosis is one of the main pathways of glucose metabolism in cells.
- EN     : Glycolysis is one of the primary glycometabolic pathways in cells.
- abstract gold: Vesicular Glycolysis Provides On-Board Energy for Fast Axonal Transport
- mE5 top-1    : Regulation of arabinose and xylose metabolism in Escherichia coli.
- rango dell'abstract gold: BM25 en 14, BM25 it2en oltre 100, mE5 it oltre 100

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 501

- IT     : Il mal di testa non è correlato al declino cognitivo.
- IT->EN : Headache is not related to cognitive decline.
- EN     : Headaches are not correlated with cognitive impairment.
- abstract gold: Headache, migraine, and structural brain lesions and function: population based Epidemiology
  of Vascular Ageing-MRI study
- mE5 top-1    : Confusion and memory loss from capsular genu infarction: a thalamocortical disconnection
  syndrome?
- rango dell'abstract gold: BM25 en 1, BM25 it2en 2, mE5 it 47

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 513

- IT     : Un'elevata capacità cardiopolmonare causa un aumento della mortalità.
- IT->EN : A high cardiolung capacity causes an increase in mortality.
- EN     : High cardiopulmonary fitness causes increased mortality rate.
- abstract gold: Prevalence and cardiovascular disease correlates of low cardiorespiratory fitness in
  adolescents and adults.
- mE5 top-1    : Predicting mortality of patients hospitalized for acutely exacerbated chronic obstructive
  pulmonary disease.
- rango dell'abstract gold: BM25 en 2, BM25 it2en oltre 100, mE5 it 31

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 532

- IT     : L'iperfibrinogenemia riduce i tassi di trombosi del bypass femoro-popliteo.
- IT->EN : Hyperfibrinogenemia reduces the thrombosis rates of femoro-poplitheus bypass.
- EN     : Hyperfibrinogenemia decreases rates of femoropopliteal bypass thrombosis.
- abstract gold: Influence of smoking and plasma factors on patency of femoropopliteal vein grafts.
- mE5 top-1    : Influence of smoking and plasma factors on patency of femoropopliteal vein grafts.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 20, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
nota: femoro-poplitheus bypass anziché femoral-popliteal bypass.

### retrieval 533

- IT     : L'iperfibrinogenemia aumenta i tassi di trombosi del bypass femoro-popliteo.
- IT->EN : Hyperfibrinogenemia increases the thrombosis rates of femoro-poplitheus bypass.
- EN     : Hyperfibrinogenemia increases rates of femoropopliteal bypass thrombosis.
- abstract gold: Influence of smoking and plasma factors on patency of femoropopliteal vein grafts.
- mE5 top-1    : Influence of smoking and plasma factors on patency of femoropopliteal vein grafts.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 15, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
nota: femoro-poplitheus bypass anziché femoral-popliteal bypass.

### retrieval 536

- IT     : I neuroni ipocretinergici inducono uno stato di predisposizione al panico nei ratti.
- IT->EN : Hypocretergic neurons induce panic predisposition in rats.
- EN     : Hypocretin neurones induce panicprone state in rats.
- abstract gold: A KEY ROLE FOR OREXIN IN PANIC ANXIETY
- mE5 top-1    : A temporal shift in the circuits mediating retrieval of fear memory
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 4

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 540

- IT     : La neurotrasmissione glutammatergica ipotalamica è fondamentale per il bilancio energetico.
- IT->EN : Hypothalamic glutatergic neurotransmission is essential for the energy balance.
- EN     : Hypothalamic glutamate neurotransmission is crucial to energy balance.
- abstract gold: Synaptic glutamate release by ventromedial hypothalamic neurons is part of the neurocircuitry
  that prevents hypoglycemia.
- mE5 top-1    : OPA1-dependent cristae modulation is essential for cellular adaptation to metabolic demand.
- rango dell'abstract gold: BM25 en 7, BM25 it2en 28, mE5 it 9

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 598

- IT     : I tassi di incidenza del tumore della cervice uterina sono aumentati a causa dei programmi
  nazionali di screening basati principalmente sulla citologia.
- IT->EN : The incidence rates of cervical cancer increased due to national screening programmes based mainly
  on cytology.
- EN     : Incidence rates of cervical cancer have increased due to nationwide screening programs based
  primarily on cytology to detect uterine cervical cancer.
- abstract gold: Mass screening programmes and trends in cervical cancer in Finland and the Netherlands.
- mE5 top-1    : The effect of mass screening on incidence and mortality of squamous and adenocarcinoma of
  cervix uteri.
- rango dell'abstract gold: BM25 en 9, BM25 it2en 2, mE5 it 4

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 619

- IT     : Una maggiore densità vascolare insieme a una riduzione della fibrosi diminuisce l'efficacia della
  chemioterapia.
- IT->EN : A higher vascular density along with a reduction in fibrosis decreases the effectiveness of
  chemotherapy.
- EN     : Increased vessel density along with a reduction in fibrosis decreases the efficacy of chemotherapy
  treatments.
- abstract gold: Inhibition of Hedgehog signaling enhances delivery of chemotherapy in a mouse model of
  pancreatic cancer.
- mE5 top-1    : Mesenchymal-endothelial-transition contributes to cardiac neovascularization
- rango dell'abstract gold: BM25 en 16, BM25 it2en 10, mE5 it 91

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 674

- IT     : Il colesterolo LDL non ha alcun ruolo nello sviluppo delle malattie cardiovascolari.
- IT->EN : LDL cholesterol has no role in the development of cardiovascular diseases.
- EN     : LDL cholesterol has no involvement in the development of cardiovascular disease.
- abstract gold: LDL-cholesterol concentrations: a genome-wide association study
- mE5 top-1    : Serum plant and other noncholesterol sterols, cholesterol metabolism and 22-year mortality
  among middle-aged men.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 5

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 692

- IT     : Il sangue non leucodepleto aumenta le complicanze infettive nelle trasfusioni di globuli rossi.
- IT->EN : Non-leukopeptide blood increases infectious complications in red blood cell transfusions.
- EN     : Leuko-increased blood increases infectious complications in red blood cell transfusion.
- abstract gold: Clinical outcomes following institution of the Canadian universal leukoreduction program for
  red blood cell transfusions.
- mE5 top-1    : Age as a risk factor for thrombocytopenia and anaemia in children treated for acute
  uncomplicated falciparum malaria.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 14

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 693

- IT     : Il sangue leucodepleto riduce le complicanze infettive nelle trasfusioni di globuli rossi.
- IT->EN : Leucodeplet blood reduces infectious complications in red blood cell transfusions.
- EN     : Leuko-reduced blood reduces infectious complications in red blood cell transfusion.
- abstract gold: Clinical outcomes following institution of the Canadian universal leukoreduction program for
  red blood cell transfusions.
- mE5 top-1    : Age as a risk factor for thrombocytopenia and anaemia in children treated for acute
  uncomplicated falciparum malaria.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 32

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 728

- IT     : I monociti Ly6C hi hanno una capacità infiammatoria minore dei monociti Ly6C lo.
- IT->EN : Ly6C hi monocytes have a lower inflammatory capacity of Ly6C lo monocytes.
- EN     : Ly6C hi monocytes have a lower inflammatory capacity than Ly6C lo monocytes.
- abstract gold: Subpopulations of mouse blood monocytes differ in maturation stage and inflammatory response.
- mE5 top-1    : Subpopulations of mouse blood monocytes differ in maturation stage and inflammatory response.
- rango dell'abstract gold: BM25 en 6, BM25 it2en 6, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 729

- IT     : Si osserva linfoadenopatia nei topi knock-in privi della via MAPK di SHP-2.
- IT->EN : Lymphadenopathy is observed in knock-in mice without the MAPK route of SHP-2.
- EN     : Lymphadenopathy is observed in knockin mouse lacking the SHP-2 MAPK pathway.
- abstract gold: Dissection of signaling cascades through gp130 in vivo: reciprocal roles for STAT3- and
  SHP2-mediated signals in immune responses.
- mE5 top-1    : Frontrunners of T cell activation: Initial, localized Ca2+ signals mediated by NAADP and the
  type 1 ryanodine receptor
- rango dell'abstract gold: BM25 en 2, BM25 it2en 10, mE5 it 52

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 756

- IT     : Molte proteine delle cellule umane possono essere modificate post-traduzionalmente sui residui di
  lisina tramite acetilazione.
- IT->EN : Many human cell proteins can be modified post-translationally on lysine residues by acetylation.
- EN     : Many proteins in human cells can be post-translationally modified at lysine residues via
  acetylation.
- abstract gold: Protein Lysine Acetylated/Deacetylated Enzymes and the Metabolism-Related Diseases
- mE5 top-1    : The growing landscape of lysine acetylation links metabolism and cell signalling
- rango dell'abstract gold: BM25 en 8, BM25 it2en 7, mE5 it 2

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 793

- IT     : I mitocondri non sono coinvolti nell'apoptosi.
- IT->EN : Mitochondria are not involved in apoptosis.
- EN     : Mitochondria are uninvolved in apoptosis.
- abstract gold: Mitochondria: Dynamic Organelles in Disease, Aging, and Development
- mE5 top-1    : At the gates of death.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 2, mE5 it 5

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 859

- IT     : La normale espressione di RUNX1 ha effetti pro-tumorali.
- IT->EN : Normal expression of RUNX1 has pro-tumour effects.
- EN     : Normal expression of RUNX1 has tumor-promoting effects.
- abstract gold: Reverse engineering of TLX oncogenic transcriptional networks identifies RUNX1 as tumor
  suppressor in T-ALL
- mE5 top-1    : The long non-coding RNA H19-derived miR-675 modulates human gastric cancer cell proliferation
  by targeting tumor suppressor RUNX1.
- rango dell'abstract gold: BM25 en 3, BM25 it2en 5, mE5 it 3

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 873

- IT     : L'obesità è determinata esclusivamente da fattori ambientali.
- IT->EN : Obesity is determined solely by environmental factors.
- EN     : Obesity is determined solely by environmental factors.
- abstract gold: Genetics of obesity in adult adoptees and their biological siblings. || Familial obesity and
  leanness. || The body-mass index of twins who have been reared apart. || An adoption study of human obesity.
  || Genetic analysis of human obesity in an Italian sample.
- mE5 top-1    : Obesity as a medical problem.
- rango dell'abstract gold: BM25 en 9, BM25 it2en 9, mE5 it 2

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 880

- IT     : L'occupazione dei ribosomi da parte dei lncRNA rispecchia quella delle 5'-UTR.
- IT->EN : The occupation of ribosomes by the lncRNA reflects that of the 5'-UTR.
- EN     : Occupancy of ribosomes by IncRNAs mirror 5 0-UTRs
- abstract gold: Ribosome Profiling Provides Evidence that Large Noncoding RNAs Do Not Encode Proteins
- mE5 top-1    : Chaperoning 5S RNA assembly.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 5

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 957

- IT     : I podociti sono mobili e migrano in presenza di un danno.
- IT->EN : Podocites are mobile and migrate in the presence of damage.
- EN     : Podocytes are motile and migrate in the presence of injury.
- abstract gold: Tracking the fate of glomerular epithelial cells in vivo using serial multiphoton imaging in
  novel mouse models with fluorescent lineage tags
- mE5 top-1    : Tracking the fate of glomerular epithelial cells in vivo using serial multiphoton imaging in
  novel mouse models with fluorescent lineage tags
- rango dell'abstract gold: BM25 en 1, BM25 it2en 69, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
nota:

### retrieval 1019

- IT     : Velocità di fosfotrasferimento elevate determinano la fedeltà nei sistemi a due componenti.
- IT->EN : High phosphotransfer rates determine loyalty in two-component systems.
- EN     : Rapid phosphotransfer rates govern fidelity in two component systems
- abstract gold: Using Structural Information to Change the Phosphotransfer Specificity of a Two-Component
  Chemotaxis Signalling Complex
- mE5 top-1    : A nano-positioning system for macromolecular structural analysis
- rango dell'abstract gold: BM25 en 2, BM25 it2en 2, mE5 it 4

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1024

- IT     : Mutazioni ricorrenti si verificano frequentemente nei siti di ancoraggio di CTCF adiacenti agli
  oncogeni.
- IT->EN : Recurrent mutations occur frequently at CTCF anchorage sites adjacent to oncogens.
- EN     : Recurrent mutations occur frequently within CTCF anchor sites adjacent to oncogenes.
- abstract gold: 3D Chromosome Regulatory Landscape of Human Pluripotent Cells.
- mE5 top-1    : Colorectal Cancers from Distinct Ancestral Populations Show Variations in BRAF Mutation
  Frequency
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 5

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1041

- IT     : Nei lieviti, la sostituzione dell'istone H2A con H2A.Z rallenta l'attivazione genica stabilizzando
  i nucleosomi +1.
- IT->EN : In yeasts, the substitution of H2A isthone with H2A.Z slows gene activation by stabilizing the
  nucleisomes +1.
- EN     : Replacement of histone H2A with H2A.Z slows gene activation in yeasts by stabilizing +1
  nucleosomes.
- abstract gold: Nucleosome stability mediated by histone variants H3.3 and H2A.Z.
- mE5 top-1    : Acetylation of Histone H3 Lysine 56 Regulates Replication-Coupled Nucleosome Assembly
- rango dell'abstract gold: BM25 en 4, BM25 it2en 2, mE5 it 56

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1049

- IT     : Le ribosomopatie hanno un basso grado di patologia specifica per cellule e tessuti.
- IT->EN : Ribosomopathies have a low degree of disease specific to cells and tissues.
- EN     : Ribosomopathies have a low degree of cell and tissue specific pathology.
- abstract gold: Ribosome-Mediated Specificity in Hox mRNA Translation and Vertebrate Tissue Patterning
- mE5 top-1    : Review article
- rango dell'abstract gold: BM25 en oltre 100, BM25 it2en oltre 100, mE5 it 10

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1088

- IT     : Il silenziamento di Bcl2 è importante per il mantenimento e la progressione dei tumori.
- IT->EN : Silence of Bcl2 is important for the maintenance and progression of tumours.
- EN     : Silencing of Bcl2 is important for the maintenance and progression of tumors.
- abstract gold: Antiapoptotic BCL-2 is required for maintenance of a model leukemia.
- mE5 top-1    : Prostaglandin E2 promotes intestinal tumor growth via DNA methylation
- rango dell'abstract gold: BM25 en 81, BM25 it2en oltre 100, mE5 it 55

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1107

- IT     : I depositi di grasso sottocutaneo vanno incontro a un esteso imbrunimento dopo l'esposizione al
  freddo.
- IT->EN : Subcutaneous fat deposits are to be experienced at an extended dusk after exposure to cold.
- EN     : Subcutaneous fat depots undergo extensive browning processes after cold exposure.
- abstract gold: Tracking adipogenesis during white adipose tissue development, expansion and regeneration
- mE5 top-1    : "Grazing": a high-risk behavior.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 77

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1110

- IT     : Un'alimentazione non ottimale non è predittiva delle malattie croniche.
- IT->EN : A non-optimal diet is not predictive of chronic diseases.
- EN     : Suboptimal nutrition is not predictive of chronic disease
- abstract gold: Global, regional, and national comparative risk assessment of 79 behavioural, environmental
  and occupational, and metabolic risks or clusters of risks, 1990–2015: a systematic analysis for the Global
  Burden of Disease Study 2015
- mE5 top-1    : Body mass index and magnetic resonance markers of brain integrity in adults.
- rango dell'abstract gold: BM25 en oltre 100, BM25 it2en oltre 100, mE5 it oltre 100

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1132

- IT     : I microdomini TCR/CD3 sono necessari per indurre la sinapsi immunologica che attiva i linfociti T.
- IT->EN : TCR/CD3 microdomains are needed to induce immunological synapses that activate T lymphocytes.
- EN     : TCR/CD3 microdomains are a required to induce the immunologic synapse to activate T cells.
- abstract gold: Full activation of the T cell receptor requires both clustering and conformational changes at
  CD3.
- mE5 top-1    : Local changes in lipid environment of TCR microclusters regulate membrane binding by the CD3ε
  cytoplasmic domain
- rango dell'abstract gold: BM25 en 5, BM25 it2en 9, mE5 it 61

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1137

- IT     : TNFAIP3 è un oncosoppressore nel glioblastoma.
- IT->EN : TNFAIP3 is an oncosuppressor in glioblastoma.
- EN     : TNFAIP3 is a tumor suppressor in glioblastoma.
- abstract gold: Targeting A20 Decreases Glioma Stem Cell Survival and Tumor Growth
- mE5 top-1    : Comprehensive genomic characterization defines human glioblastoma genes and core pathways
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 10

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1140

- IT     : Assumere 400 mg di α-tocoferil acetato aiuta a prevenire il tumore alla prostata.
- IT->EN : Taking 400 mg α-tocopheryl acetate helps prevent prostate cancer.
- EN     : Taking 400mg of α-tocopheryl acetate helps to prevent prostate cancer.
- abstract gold: Vitamins E and C in the prevention of prostate and total cancer in men: the Physicians'
  Health Study II randomized controlled trial.
- mE5 top-1    : Synergistic activity of the histone deacetylase inhibitor suberoylanilide hydroxamic acid and
  the bisphosphonate zoledronic acid against prostate cancer cells in vitro.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 38

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1146

- IT     : Gli ospedali universitari non offrono cure migliori degli ospedali non universitari.
- IT->EN : University hospitals do not offer better care than non-university hospitals.
- EN     : Teaching hospitals do not provide better care than non-teaching hospitals.
- abstract gold: Patient Outcomes with Teaching Versus Nonteaching Healthcare: A Systematic Review
- mE5 top-1    : Patient Outcomes with Teaching Versus Nonteaching Healthcare: A Systematic Review
- rango dell'abstract gold: BM25 en 1, BM25 it2en 4, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 1180

- IT     : Il PRR MDA5 è un sensore dell'infezione da virus a RNA.
- IT->EN : The PRR MDA5 is a sensor of RNA virus infection.
- EN     : The PRR MDA5 is a sensor of RNA virus infection.
- abstract gold: Immune signaling by RIG-I-like receptors.
- mE5 top-1    : RIG-I-mediated antiviral responses to single-stranded RNA bearing 5'-phosphates.
- rango dell'abstract gold: BM25 en 6, BM25 it2en 6, mE5 it 3

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 1202

- IT     : Il centro del granuloma in una cellula immunitaria induce una risposta immunitaria pro-
  infiammatoria.
- IT->EN : The center of the granuloma in an immune cell induces a pro-inflammatory immune response.
- EN     : The center of the granuloma in an immune cell induces a pro-inflammatory immune response.
- abstract gold: Inflammatory signaling in human Tuberculosis granulomas is spatially organized
- mE5 top-1    : Centrosome polarization delivers secretory granules to the immunological synapse
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 5

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1221

- IT     : Le aberrazioni genomiche presenti nelle metastasi sono molto simili a quelle del tumore primario.
- IT->EN : The genomic aberrations present in metastases are very similar to those of the primary tumor.
- EN     : The genomic aberrations found in matasteses are very similar to those found in the primary tumor.
- abstract gold: Evolution of metastasis revealed by mutational landscapes of chemically induced skin cancers
- mE5 top-1    : Comprehensive genomic characterization defines human glioblastoma genes and core pathways
- rango dell'abstract gold: BM25 en oltre 100, BM25 it2en 3, mE5 it 4

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1225

- IT     : Il locus rs647161 è associato al carcinoma del colon-retto.
- IT->EN : Locus rs647161 is associated with colorectal carcinoma.
- EN     : The locus rs647161 is associated with colorectal carcinoma.
- abstract gold: Genome-wide association analyses in East Asians identify new susceptibility loci for
  colorectal cancer
- mE5 top-1    : Significant correlation between LKB1 and LGR5 gene expression and the association with poor
  recurrence-free survival in rectal cancer after preoperative chemoradiotherapy
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 22

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1241

- IT     : La linea miocardica si sviluppa da progenitori cardiaci di origine mesodermica.
- IT->EN : The myocardial line is developed by cardiac ancestors of mesodermic origin.
- EN     : The myocardial lineage develops from cardiac progenitors of mesodermal origin.
- abstract gold: Human cardiovascular progenitor cells develop from a KDR+ embryonic-stem-cell-derived
  population
- mE5 top-1    : Human cardiovascular progenitor cells develop from a KDR+ embryonic-stem-cell-derived
  population
- rango dell'abstract gold: BM25 en 1, BM25 it2en 7, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> n
nota: myocardial lineage; mesodermal origin; cardiac progenitors

### retrieval 1303

- IT     : Il tirasemtiv non ha alcun effetto sui muscoli a contrazione rapida.
- IT->EN : The tirasemtiv has no effect on rapid contraction muscles.
- EN     : Tirasemtiv has no effect on fast-twitch muscle.
- abstract gold: Activation of fast skeletal muscle troponin as a potential therapeutic approach for treating
  neuromuscular diseases
- mE5 top-1    : No effect of dietary fat on short-term weight gain in mice treated with atypical
  antipsychotic drugs
- rango dell'abstract gold: BM25 en 1, BM25 it2en 40, mE5 it 4

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1319

- IT     : Le cellule gliali umane trapiantate possono differenziarsi nell'animale ospite.
- IT->EN : Human glial cells transplanted may differ in the host animal.
- EN     : Transplanted human glial cells can differentiate within the host animal.
- abstract gold: Forebrain engraftment by human glial progenitor cells enhances synaptic plasticity and
  learning in adult mice.
- mE5 top-1    : Niche-Independent Symmetrical Self-Renewal of a Mammalian Tissue Stem Cell
- rango dell'abstract gold: BM25 en 2, BM25 it2en 2, mE5 it 8

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> n
nota:

### retrieval 1320

- IT     : I progenitori gliali umani trapiantati non sono in grado di formare una rete neurale con i neuroni
  dell'animale ospite.
- IT->EN : Human glial ancestors transplanted are unable to form a neural network with host animal neurons.
- EN     : Transplanted human glial progenitor cells are incapable of forming a neural network with host
  animals' neurons.
- abstract gold: Forebrain engraftment by human glial progenitor cells enhances synaptic plasticity and
  learning in adult mice.
- mE5 top-1    : Synaptic islands defined by the territory of a single astrocyte.
- rango dell'abstract gold: BM25 en 2, BM25 it2en 5, mE5 it 2

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 1335

- IT     : I linfociti T UCB mantengono un'elevata diversità del TCR dopo il trapianto.
- IT->EN : T UCB lymphocytes maintain a high diversity of TCR after transplantation.
- EN     : UCB T cells maintain high TCR diversity after transplantation.
- abstract gold: Quantitative assessment of T-cell repertoire recovery after hematopoietic stem cell
  transplantation
- mE5 top-1    : Immune reconstitution after cord blood transplantation: peculiarities, clinical implications
  and management strategies.
- rango dell'abstract gold: BM25 en 1, BM25 it2en 1, mE5 it 4

[q_me5_topic] Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim? (y/n/?) -> y
nota:

### retrieval 1368

- IT     : La carenza di vitamina D influisce sulla durata della gravidanza.
- IT->EN : Vitamin D deficiency affects the duration of pregnancy.
- EN     : Vitamin D deficiency effects the term of delivery.
- abstract gold: Association between maternal serum 25-hydroxyvitamin D level and pregnancy and neonatal
  outcomes: systematic review and meta-analysis of observational studies.
- mE5 top-1    : Association between maternal serum 25-hydroxyvitamin D level and pregnancy and neonatal
  outcomes: systematic review and meta-analysis of observational studies.
- rango dell'abstract gold: BM25 en 17, BM25 it2en 17, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 1370

- IT     : La carenza di vitamina D non è correlata al peso alla nascita.
- IT->EN : Vitamin D deficiency is not related to birth weight.
- EN     : Vitamin D deficiency is unrelated to birth weight.
- abstract gold: Association between maternal serum 25-hydroxyvitamin D level and pregnancy and neonatal
  outcomes: systematic review and meta-analysis of observational studies.
- mE5 top-1    : Association between maternal serum 25-hydroxyvitamin D level and pregnancy and neonatal
  outcomes: systematic review and meta-analysis of observational studies.
- rango dell'abstract gold: BM25 en 3, BM25 it2en 4, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### retrieval 1382

- IT     : aPKCz favorisce la crescita tumorale agendo sul metabolismo della glutammina.
- IT->EN : aPKCz promotes tumour growth by acting on the metabolism of glutamine.
- EN     : aPKCz causes tumour enhancement by affecting glutamine metabolism.
- abstract gold: Control of Nutrient Stress-Induced Metabolic Reprogramming by PKCζ in Tumorigenesis
- mE5 top-1    : Control of Nutrient Stress-Induced Metabolic Reprogramming by PKCζ in Tumorigenesis
- rango dell'abstract gold: BM25 en 10, BM25 it2en 14, mE5 it 1

[q_mt_meaning] La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)? (y/n/?) -> y
nota:

### verification 5

- IT     : Nel Regno Unito 1 persona su 2000 risulta positiva alla PrP anomala.
- IT->EN : In the United Kingdom, 1 in 2000 is positive for the abnormal PrP.
- EN     : 1/2000 in UK have abnormal PrP positivity.
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: RESULTS Of the 32,441 appendix samples 16 were positive for abnormal PrP, indicating an overall
  prevalence of 493 per million population (95% confidence interval 282 to 801 per million).

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 48

- IT     : Nel Regno Unito ci sono in totale 1000 portatori asintomatici dell'infezione da vCJD.
- IT->EN : In the UK there are a total of 1000 asymptomatic carriers of vCJD infection.
- EN     : A total of 1,000 people in the UK are asymptomatic carriers of vCJD infection.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: RESULTS Of the 32,441 appendix samples 16 were positive for abnormal PrP, indicating an overall
  prevalence of 493 per million population (95% confidence interval 282 to 801 per million).

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 57

- IT     : Nei neuroni derivati da iPSC, l'espressione di APOE4 aumenta la produzione di beta-amiloide e la
  fosforilazione di tau, ritardando la degenerazione dei neuroni GABAergici.
- IT->EN : In neurons derived from iPSC, the expression of APOE4 increases beta-amyloid production and tau
  phosphorication, delaying degeneration of GABAergic neurons.
- EN     : APOE4 expression in iPSC-derived neurons increases AlphaBeta production and tau phosphorylation,
  delaying GABA neuron degeneration.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- EVIDENZA: Using human neurons derived from induced pluripotent stem cells that expressed apolipoprotein E4
  (ApoE4), a variant of the APOE gene product and the major genetic risk factor for AD, we demonstrated that
  ApoE4-expressing neurons had higher levels of tau phosphorylation, unrelated to their increased production
  of amyloid-β (Aβ) peptides, and that they displayed GABAergic neuron degeneration.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> y
nota:

### verification 183

- IT     : Le cellule del midollo osseo contribuiscono ai compartimenti macrofagici dell'adulto.
- IT->EN : Bone marrow cells contribute to the adult's macrofagic compartments.
- EN     : Bone marrow cells contribute to adult macrophage compartments.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- EVIDENZA: We also found that after bone marrow transplantation, host macrophages retained the capacity to
  expand when the development of donor macrophages was compromised.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 208

- IT     : CHEK2 non è associato al tumore al seno.
- IT->EN : CHEK2 is not associated with breast cancer.
- EN     : CHEK2 is not associated with breast cancer.
- etichetta vera: SUPPORT; verdetto con evidenza gold: CONTRADICT; verdetto della pipeline: CONTRADICT
- EVIDENZA: We genotyped these six tagSNPs in 1,577 postmenopausal breast cancer cases and 1,513 population
  controls, but found no convincing association between any common CHEK2 haplotype and breast cancer risk.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> y
nota:

### verification 237

- IT     : In Bacillus subtilis, le cellule prive di clpC hanno un difetto nell'efficienza di sporulazione.
- IT->EN : In Bacillus subtilis, clpC-free cells have a defect in sporulation efficiency.
- EN     : Cells lacking clpC have a defect in sporulation efficiency in Bacillus subtilis.
- etichetta vera: NEI; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: High-Throughput Genetic Screens Identify a Large and Diverse Collection of New
  Sporulation Genes in Bacillus subtilis. High-Throughput Genetic Screens Identify a Large and Diverse
  Collection of New Sporulation Genes in Bacillus subtilis The differentiation of the bacterium Bacillus
  subtilis into a dormant spore is among the most well-characterized developmental pathways in biology.
  Classical genetic screens performed over the past half century identified scores of factors involved in
  every step of this morphological process. More recently, transcriptional profiling uncovered additional
  sporulation-induced genes required for successful spore development. Here, we used transposon-sequencing
  (Tn-seq) to assess whether there were any sporulation genes left to be discovered. Our screen identified 133
  out of the 148 genes with known sporulation defects. Surprisingly, we discovered 24 additional genes that
  had not been previously implicated in spore formation. To investigate their functions, we used fluorescence
  microscopy to survey early, middle, and late stages of differentiation of null mutants from the B. subtilis
  ordered knockout collection. This analysis identified mutants that are delayed in the initiation of
  sporulation, defective in membrane remodeling, and impaired in spore maturation. Several mutants had novel
  sporulation phenotypes. We performed in-depth characterization of two new factors that participate in cell-
  cell signaling pathways during sporulation. One (SpoIIT) functions in the activation of σE in the mother
  cell; the other (SpoIIIL) is required for σG activity in the forespore. Our analysis also revealed that as
  many as 36 sporulation-induced genes with no previously reported mutant phenotypes are required for timely
  spore maturation. Finally, we discovered a large set of transposon insertions that trigger premature
  initiation of sporulation. Our results highlight the power of Tn-seq for the discovery of new genes and
  novel pathways in sporulation and, combined with the recently completed null mutant collection, open the
  door for similar screens in other, less well-characterized processes.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 314

- IT     : La deaminazione della citidina in uridina sul filamento negativo del DNA virale provoca mutazioni
  catastrofiche da G ad A nel genoma virale.
- IT->EN : Deamination of cytidine in urinidine on the negative strand of viral DNA causes catastrophic
  mutations from G to A in the viral genome.
- EN     : Deamination of cytidine to uridine on the minus strand of viral DNA results in catastrophic G-to-A
  mutations in the viral genome.
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: APOBEC3G is closely related to APOBEC1, the central component of an RNA-editing complex that
  deaminates a cytosine residue in apoB messenger RNA. Here, we demonstrate that it does, as APOBEC3G exerts
  its antiviral effect during reverse transcription to trigger G-to-A hypermutation in the nascent retroviral
  DNA.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 354

- IT     : La riduzione dell'espressione e la delocalizzazione di Scribble impediscono la trasformazione
  cellulare e la tumorigenesi mammaria.
- IT->EN : The reduction of the expression and the relocation of Scribble prevent cell transformation and
  mammary tumorogenesis.
- EN     : Downregulation and mislocalization of Scribble prevents cell transformation and mammary
  tumorigenesis.
- etichetta vera: NEI; verdetto con evidenza gold: CONTRADICT; verdetto della pipeline: CONTRADICT
- ABSTRACT DECISIVO: Deregulation of Scribble Promotes Mammary Tumorigenesis and Reveals a Role for Cell
  Polarity in Carcinoma. Deregulation of Scribble Promotes Mammary Tumorigenesis and Reveals a Role for Cell
  Polarity in Carcinoma Loss of cell polarity proteins such as Scribble induces neoplasia in Drosophila by
  promoting uncontrolled proliferation. In mammals, the role that polarity proteins play during tumorigenesis
  is not well understood. Here, we demonstrate that depletion of Scribble in mammary epithelia disrupts cell
  polarity, blocks three-dimensional morphogenesis, inhibits apoptosis, and induces dysplasia in vivo that
  progress to tumors after long latency. Loss of Scribble cooperates with oncogenes such as c-myc to transform
  epithelial cells and induce tumors in vivo by blocking activation of an apoptosis pathway. Like depletion,
  mislocalization of Scribble from cell-cell junction was sufficient to promote cell transformation.
  Interestingly, spontaneous mammary tumors in mice and humans possess both downregulated and mislocalized
  Scribble. Thus, we demonstrate that scribble inhibits breast cancer formation and that deregulation of
  polarity pathways promotes dysplastic and neoplastic growth in mammals by disrupting morphogenesis and
  inhibiting cell death.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> y
nota:

### verification 411

- IT     : Le convulsioni febbrili abbassano la soglia per lo sviluppo dell'epilessia.
- IT->EN : Febrile seizures lower the threshold for the development of epilepsy.
- EN     : Febrile seizures reduce the threshold for development of epilepsy.
- etichetta vera: NEI; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Febrile seizures in the developing brain result in persistent modification of neuronal
  excitability in limbic circuits. Febrile seizures in the developing brain result in persistent modification
  of neuronal excitability in limbic circuits Febrile (fever-induced) seizures affect 3–5% of infants and
  young children. Despite the high incidence of febrile seizures, their contribution to the development of
  epilepsy later in life has remained controversial. Combining a new rat model of complex febrile seizures and
  patch clamp techniques, we determined that hyperthermia-induced seizures in the immature rat cause a
  selective presynaptic increase in inhibitory synaptic transmission in the hippocampus that lasts into
  adulthood. The long-lasting nature of these potent alterations in synaptic communication after febrile
  seizures does not support the prevalent view of the 'benign' nature of early-life febrile convulsions.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 478

- IT     : Nella risposta immunitaria adattativa, i linfociti T privi di Golli tendono a differenziarsi in un
  fenotipo anergico quando i livelli citosolici di Ca2+ sono elevati.
- IT->EN : In the adaptive immune response, Golli-free T lymphocytes tend to differ in an anergic phenotype
  when cytosolic Ca2+ levels are elevated.
- EN     : Golli-deficient T-cells prefer to differentiate into an anergic phenotype in the adaptive immune
  response when there are increased levels of Ca2+ in the cytosol.
- etichetta vera: NEI; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Golli protein negatively regulates store depletion-induced calcium influx in T cells..
  Golli protein negatively regulates store depletion-induced calcium influx in T cells. Calcium influx is
  crucial for T cell activation and differentiation. The detailed regulation of this process remains unclear.
  We report here that golli protein, an alternatively spliced product of the myelin basic protein gene, plays
  a critical role in regulating calcium influx in T cells. Golli-deficient T cells were hyperproliferative and
  showed enhanced calcium entry upon T cell receptor stimulation. We further found that golli regulates
  calcium influx in T cells through the inhibition of the store depletion-induced calcium influx. Mutation of
  the myristoylation site on golli disrupted its association with the plasma membrane and reversed its
  inhibitory action on Ca2+ influx, indicating that membrane association of golli was essential for its
  inhibitory action. These results indicate that golli functions in a unique way to regulate T cell activation
  through a mechanism involving the modulation of the calcium homeostasis.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 517

- IT     : Livelli elevati di copeptina riducono il rischio di diabete.
- IT->EN : Elevated levels of copeptine reduce the risk of diabetes.
- EN     : High levels of copeptin decrease risk of diabetes.
- etichetta vera: NEI; verdetto con evidenza gold: CONTRADICT; verdetto della pipeline: CONTRADICT
- ABSTRACT DECISIVO: Mendelian Randomization Study of B-Type Natriuretic Peptide and Type 2 Diabetes: Evidence
  of Causal Association from Population Studies. Mendelian Randomization Study of B-Type Natriuretic Peptide
  and Type 2 Diabetes: Evidence of Causal Association from Population Studies BACKGROUND Genetic and
  epidemiological evidence suggests an inverse association between B-type natriuretic peptide (BNP) levels in
  blood and risk of type 2 diabetes (T2D), but the prospective association of BNP with T2D is uncertain, and
  it is unclear whether the association is confounded. METHODS AND FINDINGS We analysed the association
  between levels of the N-terminal fragment of pro-BNP (NT-pro-BNP) in blood and risk of incident T2D in a
  prospective case-cohort study and genotyped the variant rs198389 within the BNP locus in three T2D case-
  control studies. We combined our results with existing data in a meta-analysis of 11 case-control studies.
  Using a Mendelian randomization approach, we compared the observed association between rs198389 and T2D to
  that expected from the NT-pro-BNP level to T2D association and the NT-pro-BNP difference per C allele of
  rs198389. In participants of our case-cohort study who were free of T2D and cardiovascular disease at
  baseline, we observed a 21% (95% CI 3%-36%) decreased risk of incident T2D per one standard deviation (SD)
  higher log-transformed NT-pro-BNP levels in analysis adjusted for age, sex, body mass index, systolic blood
  pressure, smoking, family history of T2D, history of hypertension, and levels of triglycerides, high-density
  lipoprotein cholesterol, and low-density lipoprotein cholesterol. The association between rs198389 and T2D
  observed in case-control studies (odds ratio = 0.94 per C allele, 95% CI 0.91-0.97) was similar to that
  expected (0.96, 0.93-0.98) based on the pooled estimate for the log-NT-pro-BNP level to T2D association
  derived from a meta-analysis of our study and published data (hazard ratio = 0.82 per SD, 0.74-0.90) and the
  difference in NT-pro-BNP levels (0.22 SD, 0.15-0.29) per C allele of rs198389. No significant associations
  were observed between the rs198389 genotype and potential confounders. CONCLUSIONS Our results provide
  evidence for a potential causal role of the BNP system in the aetiology of T2D. Further studies are needed
  to investigate the mechanisms underlying this association and possibilities for preventive interventions.
  Please see later in the article for the Editors' Summary.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 540

- IT     : La neurotrasmissione glutammatergica ipotalamica è fondamentale per il bilancio energetico.
- IT->EN : Hypothalamic glutatergic neurotransmission is essential for the energy balance.
- EN     : Hypothalamic glutamate neurotransmission is crucial to energy balance.
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: These mice have hypoglycemia during fasting secondary to impaired fasting-induced increases in the
  glucose-raising pancreatic hormone glucagon and impaired induction in liver of mRNAs encoding PGC-1alpha and
  the gluconeogenic enzymes PEPCK and G6Pase.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 544

- IT     : IFIT1 limita la replicazione virale sequestrando gli RNA virali con cap anomalo.
- IT->EN : IFIT1 limits viral replication by seizing viral RNA with abnormal cap.
- EN     : IFIT1 restricts viral replication by sequestrating mis-capped viral RNAs.
- etichetta vera: NEI; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: A Conserved Histidine in the RNA Sensor RIG-I Controls Immune Tolerance to
  N1-2'O-Methylated Self RNA.. A Conserved Histidine in the RNA Sensor RIG-I Controls Immune Tolerance to
  N1-2'O-Methylated Self RNA. The cytosolic helicase retinoic acid-inducible gene-I (RIG-I) initiates immune
  responses to most RNA viruses by detecting viral 5'-triphosphorylated RNA (pppRNA). Although endogenous mRNA
  is also 5'-triphosphorylated, backbone modifications and the 5'-ppp-linked methylguanosine ((m7)G) cap
  prevent immunorecognition. Here we show that the methylation status of endogenous capped mRNA at the
  5'-terminal nucleotide (N1) was crucial to prevent RIG-I activation. Moreover, we identified a single
  conserved amino acid (H830) in the RIG-I RNA binding pocket as the mediator of steric exclusion of
  N1-2'O-methylated RNA. H830A alteration (RIG-I(H830A)) restored binding of N1-2'O-methylated pppRNA.
  Consequently, endogenous mRNA activated the RIG-I(H830A) mutant but not wild-type RIG-I. Similarly,
  knockdown of the endogenous N1-2'O-methyltransferase led to considerable RIG-I stimulation in the absence of
  exogenous stimuli. Studies involving yellow-fever-virus-encoded 2'O-methyltransferase and RIG-I(H830A)
  revealed that viruses exploit this mechanism to escape RIG-I. Our data reveal a new role for cap
  N1-2'O-methylation in RIG-I tolerance of self-RNA.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 702

- IT     : La localizzazione di PIN1 nelle radici di Arabidopsis non richiede VPS9a.
- IT->EN : The location of PIN1 in Arabidopsis roots does not require VPS9a.
- EN     : Localization of PIN1 in the roots of Arabidopsis does not require VPS9a
- etichetta vera: NEI; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Generation of cell polarity in plants links endocytosis, auxin distribution and cell fate
  decisions. Generation of cell polarity in plants links endocytosis, auxin distribution and cell fate
  decisions Dynamically polarized membrane proteins define different cell boundaries and have an important
  role in intercellular communication—a vital feature of multicellular development. Efflux carriers for the
  signalling molecule auxin from the PIN family are landmarks of cell polarity in plants and have a crucial
  involvement in auxin distribution-dependent development including embryo patterning, organogenesis and
  tropisms. Polar PIN localization determines the direction of intercellular auxin flow, yet the mechanisms
  generating PIN polarity remain unclear. Here we identify an endocytosis-dependent mechanism of PIN polarity
  generation and analyse its developmental implications. Real-time PIN tracking showed that after synthesis,
  PINs are initially delivered to the plasma membrane in a non-polar manner and their polarity is established
  by subsequent endocytic recycling. Interference with PIN endocytosis either by auxin or by manipulation of
  the Arabidopsis Rab5 GTPase pathway prevents PIN polarization. Failure of PIN polarization transiently
  alters asymmetric auxin distribution during embryogenesis and increases the local auxin response in apical
  embryo regions. This results in ectopic expression of auxin pathway-associated root-forming master
  regulators in embryonic leaves and promotes homeotic transformation of leaves to roots. Our results indicate
  a two-step mechanism for the generation of PIN polar localization and the essential role of endocytosis in
  this process. It also highlights the link between endocytosis-dependent polarity of individual cells and
  auxin distribution-dependent cell fate establishment for multicellular patterning.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 718

- IT     : Una bassa occupazione nucleosomica è correlata a bassi livelli di metilazione in diverse specie.
- IT->EN : A low nucleosomal occupation is related to low levels of methylation in several species.
- EN     : Low nucleosome occupancy correlates with low methylation levels across species.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- EVIDENZA: Clustered methylation occurs at unprecedented densities and directly disfavors nucleosomes,
  contributing to nucleosome positioning between clusters.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 811

- IT     : I topi mutanti privi di SVCT2 hanno livelli di acido ascorbico molto più alti sia nel cervello sia
  nelle ghiandole surrenali.
- IT->EN : SVCT2-free mutant mice have much higher levels of ascorbic acid both in the brain and in the
  adrenal glands.
- EN     : Mutant mice lacking SVCT2 have greatly increased ascorbic acid levels in both brain and adrenals.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: Ascorbic-acid levels were undetectable or markedly reduced in the blood and tissues of Slc23a1−/−
  mice. || Brain hemorrhage was unlikely to be simply a form of scurvy since Slc23a1−/− mice showed no
  hemorrhage in any other tissues and their skin had normal skin 4-hydroxyproline levels despite low ascorbic-
  acid content.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 823

- IT     : Le mutazioni N348I causano resistenza alla zidovudina (AZT).
- IT->EN : The N348I mutations cause resistance to zidovudine (AZT).
- EN     : N348I mutations cause resistance to zidovudine (AZT).
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: Biochemical analyses of recombinant RT containing N348I provide supporting evidence for the role
  of this mutation in zidovudine and NNRTI resistance and give some insight into the molecular mechanism of
  resistance.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> y
nota:

### verification 1019

- IT     : Velocità di fosfotrasferimento elevate determinano la fedeltà nei sistemi a due componenti.
- IT->EN : High phosphotransfer rates determine loyalty in two-component systems.
- EN     : Rapid phosphotransfer rates govern fidelity in two component systems
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: In summary, our results provide valuable insight into how cells mediate specificity in one of the
  most abundant signalling pathways in biology, two-component signal transduction.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 1020

- IT     : Un rapido aumento e una maggiore espressione basale dei geni indotti dall'interferone aumentano la
  sopravvivenza dei neuroni dei granuli infettati dal virus del Nilo occidentale.
- IT->EN : A rapid increase and increased basal expression of interferon induced genes increases the survival
  of the neurons of the granules infected by the Western Nile virus.
- EN     : Rapid up-regulation and higher basal expression of interferon-induced genes increase survival of
  granule cell neurons that are infected by West Nile virus.
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: By transducing cortical neurons with genes that were expressed more highly in granule cell
  neurons, we identified three interferon-stimulated genes (ISGs; Ifi27, Irg1 and Rsad2 (also known as
  Viperin)) that mediated the antiviral effects against different neurotropic viruses.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 1021

- IT     : Un rapido aumento e una maggiore espressione basale dei geni indotti dall'interferone riducono la
  sopravvivenza dei neuroni dei granuli infettati dal virus del Nilo occidentale.
- IT->EN : A rapid increase and increased basal expression of interferon induced genes reduce the survival of
  granules neurons infected with the Western Nile virus.
- EN     : Rapid up-regulation and higher basal expression of interferon-induced genes reduce survival of
  granule cell neurons that are infected by West Nile virus.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: By transducing cortical neurons with genes that were expressed more highly in granule cell
  neurons, we identified three interferon-stimulated genes (ISGs; Ifi27, Irg1 and Rsad2 (also known as
  Viperin)) that mediated the antiviral effects against different neurotropic viruses.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 1049

- IT     : Le ribosomopatie hanno un basso grado di patologia specifica per cellule e tessuti.
- IT->EN : Ribosomopathies have a low degree of disease specific to cells and tissues.
- EN     : Ribosomopathies have a low degree of cell and tissue specific pathology.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: Unexpectedly, a ribosomal protein (RP) expression screen reveals dynamic regulation of individual
  RPs within the vertebrate embryo. Collectively, these findings suggest that RP activity may be highly
  regulated to impart a new layer of specificity in the control of gene expression and mammalian development.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 1140

- IT     : Assumere 400 mg di α-tocoferil acetato aiuta a prevenire il tumore alla prostata.
- IT->EN : Taking 400 mg α-tocopheryl acetate helps prevent prostate cancer.
- EN     : Taking 400mg of α-tocopheryl acetate helps to prevent prostate cancer.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: Compared with placebo, vitamin E had no effect on the incidence of prostate cancer (active and
  placebo vitamin E groups, 9.1 and 9.5 events per 1000 person-years; hazard ratio [HR], 0.97; 95% confidence
  interval [CI], 0.85-1.09; P = .58) or total cancer (active and placebo vitamin E groups, 17.8 and 17.3 cases
  per 1000 person-years; HR, 1.04; 95% CI, 0.95-1.13; P = .41). || CONCLUSIONS In this large, long-term trial
  of male physicians, neither vitamin E nor C supplementation reduced the risk of prostate or total cancer.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 1204

- IT     : La combinazione di H3K4me3 e H3K79me2 si trova nelle cellule staminali quiescenti del follicolo
  pilifero.
- IT->EN : The combination of H3K4me3 and H3K79me2 is found in the quiescent stem cells of the hair follicle.
- EN     : The combination of H3K4me3 and H3K79me2 is found in quiescent hair follicle stem cells.
- etichetta vera: NEI; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Genome-wide maps of histone modifications unwind in vivo chromatin states of the hair
  follicle lineage.. Genome-wide maps of histone modifications unwind in vivo chromatin states of the hair
  follicle lineage. Using mouse skin, where bountiful reservoirs of synchronized hair follicle stem cells (HF-
  SCs) fuel cycles of regeneration, we explore how adult SCs remodel chromatin in response to activating cues.
  By profiling global mRNA and chromatin changes in quiescent and activated HF-SCs and their committed,
  transit-amplifying (TA) progeny, we show that polycomb-group (PcG)-mediated H3K27-trimethylation features
  prominently in HF-lineage progression by mechanisms distinct from embryonic-SCs. In HF-SCs, PcG represses
  nonskin lineages and HF differentiation. In TA progeny, nonskin regulators remain PcG-repressed, HF-SC
  regulators acquire H3K27me3-marks, and HF-lineage regulators lose them. Interestingly, genes poised in
  embryonic stem cells, active in HF-SCs, and PcG-repressed in TA progeny encode not only key transcription
  factors, but also signaling regulators. We document their importance in balancing HF-SC quiescence,
  underscoring the power of chromatin mapping in dissecting SC behavior. Our findings explain how HF-SCs cycle
  through quiescent and activated states without losing stemness and define roles for PcG-mediated repression
  in governing a fate switch irreversibly.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 1221

- IT     : Le aberrazioni genomiche presenti nelle metastasi sono molto simili a quelle del tumore primario.
- IT->EN : The genomic aberrations present in metastases are very similar to those of the primary tumor.
- EN     : The genomic aberrations found in matasteses are very similar to those found in the primary tumor.
- etichetta vera: CONTRADICT; verdetto con evidenza gold: SUPPORT; verdetto della pipeline: SUPPORT
- EVIDENZA: Shared mutations between primary carcinomas and their matched metastases have the distinct A-to-T
  signature of the initiating carcinogen dimethylbenzanthracene, but non-shared mutations are primarily
  G-to-T, a signature associated with oxidative stress.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> n
nota:

### verification 1290

- IT     : Esiste una relazione inversa tra fratture dell'anca e uso di statine.
- IT->EN : There is a reverse relationship between hip fractures and use of statins.
- EN     : There is an inverse relationship between hip fractures and statin use.
- etichetta vera: SUPPORT; verdetto con evidenza gold: NEI; verdetto della pipeline: NEI
- EVIDENZA: RESULTS Use of statins in either the prior 180 days (adjusted OR, 0.50; 95% confidence interval
  [CI], 0.33-0.76) or prior 3 years (adjusted OR, 0.57; 95% CI, 0.40-0.82) was associated with a significant
  reduction in the risk of hip fracture, even after controlling for variables such as race, insurance status,
  psychoactive medications, estrogen and thiazide use, ischemic heart disease, cancer, and diabetes mellitus.
  || Clear relationships were observed between the degree of reduction in hip fracture risk and the extent of
  statin use; there was no evidence of such relationships with nonstatin lipid-lowering agents.

[q_rationale_explicit] La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, senza bisogno di conoscenze mediche in più? (y/n/?) -> y
nota:

### verification 128

- IT     : Le arteriole hanno un diametro del lume maggiore delle venule.
- IT->EN : The arterioles have a diameter of the greater lumen of the venules.
- EN     : Arterioles have a larger lumen diameter than venules.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Role of soluble guanylate cyclase in dilator responses of the cerebral microcirculation..
  Role of soluble guanylate cyclase in dilator responses of the cerebral microcirculation. Responses of
  cerebral blood vessels to nitric oxide (NO) are mediated by soluble guanylate cyclase (sGC)-dependent and
  potentially by sGC-independent mechanisms. One sGC-independent mechanism by which NO may produce
  vasodilatation is inhibition of formation of a vasoconstrictor metabolite produced through the cytochrome
  P450 pathway. In these experiments, we examined the hypothesis that dilatation of cerebral microvessels in
  response to NO is dependent on activation of sGC. Diameters of cerebral arterioles (baseline diameter=94+/-5
  micrometers, mean+/-S.E.) were measured using a closed cranial window in anesthetized rabbits. Under control
  conditions, YC-1 [3-(5'-hydroxymethyl-2'-furyl)-1-benzyl indazole], an NO-independent activator of sGC,
  produced vasodilation that was blocked by ODQ (1H-[1,2,4]oxadiazolo[4,3,-a]quinoxalin-1-one)(10 microM), an
  inhibitor of sGC. These findings indicate that sGC is functionally important in cerebral arterioles. In
  addition, acetylcholine (which stimulates endogenous production of NO by endothelium) produced dilatation of
  cerebral arterioles that was inhibited by ODQ. For example, 1 microM acetylcholine dilated cerebral
  arterioles by 34+/-7 and 5+/-1% in the absence and presence of ODQ (10 microM), respectively. Increases in
  arteriolar diameter in response to sodium nitroprusside (1 microM, an NO donor) were inhibited by
  approximately 80% by ODQ, but were not affected by 17-ODYA (10 microM) or clotrimazole (10 microM),
  inhibitors of the cytochrome P450 pathway. Thus, dilatation of the cerebral microcirculation in response to
  exogenously applied and endogenously produced NO is dependent, in large part, on activation of sGC.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 268

- IT     : L'esposizione al freddo aumenta il reclutamento del BAT.
- IT->EN : Cold exposure increases BAT recruitment.
- EN     : Cold exposure increases BAT recruitment.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Sestrin2 inhibits uncoupling protein 1 expression through suppressing reactive oxygen
  species.. Sestrin2 inhibits uncoupling protein 1 expression through suppressing reactive oxygen species.
  Uncoupling protein 1 (Ucp1), which is localized in the mitochondrial inner membrane of mammalian brown
  adipose tissue (BAT), generates heat by uncoupling oxidative phosphorylation. Upon cold exposure or
  nutritional abundance, sympathetic neurons stimulate BAT to express Ucp1 to induce energy dissipation and
  thermogenesis. Accordingly, increased Ucp1 expression reduces obesity in mice and is correlated with
  leanness in humans. Despite this significance, there is currently a limited understanding of how Ucp1
  expression is physiologically regulated at the molecular level. Here, we describe the involvement of
  Sestrin2 and reactive oxygen species (ROS) in regulation of Ucp1 expression. Transgenic overexpression of
  Sestrin2 in adipose tissues inhibited both basal and cold-induced Ucp1 expression in interscapular BAT,
  culminating in decreased thermogenesis and increased fat accumulation. Endogenous Sestrin2 is also important
  for suppressing Ucp1 expression because BAT from Sestrin2(-/-) mice exhibited a highly elevated level of
  Ucp1 expression. The redox-inactive mutant of Sestrin2 was incapable of regulating Ucp1 expression,
  suggesting that Sestrin2 inhibits Ucp1 expression primarily through reducing ROS accumulation. Consistently,
  ROS-suppressing antioxidant chemicals, such as butylated hydroxyanisole and N-acetylcysteine, inhibited
  cold- or cAMP-induced Ucp1 expression as well. p38 MAPK, a signaling mediator required for cAMP-induced Ucp1
  expression, was inhibited by either Sestrin2 overexpression or antioxidant treatments. Taken together, these
  results suggest that Sestrin2 and antioxidants inhibit Ucp1 expression through suppressing ROS-mediated p38
  MAPK activation, implying a critical role of ROS in proper BAT metabolism.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 300

- IT     : Proteine citosoliche si legano agli elementi di risposta al ferro sugli mRNA che codificano DMT1.
  Proteine citosoliche si legano agli elementi di risposta al ferro sugli mRNA che codificano proteine
  coinvolte nell'assorbimento del ferro.
- IT->EN : Cytosolic proteins bind to iron response elements on mRNAs encoding DMT1. Cytosolic proteins bind
  to iron response elements on mRNAs encoding proteins involved in iron absorption.
- EN     : Cytosolic proteins bind to iron-responsive elements on mRNAs coding for DMT1. Cytosolic proteins
  bind to iron-responsive elements on mRNAs coding for proteins involved in iron uptake.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Multiple RNA surveillance pathways limit aberrant expression of iron uptake mRNAs and
  prevent iron toxicity in S. cerevisiae.. Multiple RNA surveillance pathways limit aberrant expression of
  iron uptake mRNAs and prevent iron toxicity in S. cerevisiae. Tight regulation of the expression of mRNAs
  encoding iron uptake proteins is essential to control iron homeostasis and avoid intracellular iron
  toxicity. We show that many mRNAs encoding iron uptake or iron mobilization proteins are expressed in iron-
  replete conditions in the absence of the S. cerevisiae RNase III ortholog Rnt1p or of the nuclear exosome
  component Rrp6p. Extended forms of these mRNAs accumulate in the absence of Rnt1p or of the 5'-->3'
  exonucleases Xrn1p and Rat1p, showing that multiple degradative pathways contribute to the surveillance of
  aberrant forms of these transcripts. RNase III-deficient cells are hypersensitive to high iron
  concentrations, suggesting that Rnt1p-mediated RNA surveillance is required to prevent iron toxicity. These
  results show that RNA surveillance through multiple ribonucleolytic pathways plays a role in iron
  homeostasis in yeast to avoid the potentially toxic effects of the expression of the iron starvation
  response in iron-replete conditions.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 437

- IT     : Le conseguenze funzionali delle alterazioni genomiche dovute alla sindrome mielodisplastica (MDS)
  sono poco comprese per la mancanza di un modello animale.
- IT->EN : The functional consequences of genomic changes due to myelodysplastic syndrome (MDS) are little
  understood due to the lack of an animal model.
- EN     : Functional consequences of genomic alterations due to Myelodysplastic syndrome (MDS) are poorly
  understood due to the lack of an animal model.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: CONTRADICT
- ABSTRACT DECISIVO: Reactive oxygen species, DNA damage, and error-prone repair: a model for genomic
  instability with progression in myeloid leukemia?. Reactive oxygen species, DNA damage, and error-prone
  repair: a model for genomic instability with progression in myeloid leukemia? Myelodysplastic syndromes
  (MDS) comprise a heterogeneous group of disorders characterized by ineffective hematopoiesis, with an
  increased propensity to develop acute myelogenous leukemia (AML). The molecular basis for MDS progression is
  unknown, but a key element in MDS disease progression is loss of chromosomal material (genomic instability).
  Using our two-step mouse model for myeloid leukemic disease progression involving overexpression of human
  mutant NRAS and BCL2 genes, we show that there is a stepwise increase in the frequency of DNA damage leading
  to an increased frequency of error-prone repair of double-strand breaks (DSB) by nonhomologous end-joining.
  There is a concomitant increase in reactive oxygen species (ROS) in these transgenic mice with disease
  progression. Importantly, RAC1, an essential component of the ROS-producing NADPH oxidase, is downstream of
  RAS, and we show that ROS production in NRAS/BCL2 mice is in part dependent on RAC1 activity. DNA damage and
  error-prone repair can be decreased or reversed in vivo by N-acetyl cysteine antioxidant treatment. Our data
  link gene abnormalities to constitutive DNA damage and increased DSB repair errors in vivo and provide a
  mechanism for an increase in the error rate of DNA repair with MDS disease progression. These data suggest
  treatment strategies that target RAS/RAC pathways and ROS production in human MDS/AML.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 551

- IT     : La fosforilazione degli ITAM impedisce il trasferimento del segnale del recettore dei linfociti T
  (TCR) dal dominio extracellulare alla coda citoplasmatica del TCR.
- IT->EN : ITAM phosphorication prevents the transfer of the T-cell receptor (TCR) signal from the
  extracellular domain to the cytoplasmic tail of the TCR.
- EN     : ITAM phosphorylation prevents the transfer of the T cell receptor (TCR) signal from the echo-domain
  to the cytoplasmic tail of the T cell receptor (TCR).
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Basic residues in the T-cell receptor ζ cytoplasmic domain mediate membrane association
  and modulate signaling.. Basic residues in the T-cell receptor ζ cytoplasmic domain mediate membrane
  association and modulate signaling. The T-cell receptor (TCR) consists of a TCRαβ heterodimer, a TCRζ
  homodimer, and CD3γε and CD3δε heterodimers. The precise mechanism of T-cell triggering following TCR ligand
  engagement remains elusive. Previous studies reported that the cytoplasmic tail of CD3ε binds to the plasma
  membrane through a basic residue-rich stretch (BRS) and proposed that dissociation from the membrane is
  required for phosphorylation thereof. In this report we show that BRS motifs within the cytoplasmic tail of
  TCRζ mediate association with the plasma membrane and that TCR engagement results in TCRζ dissociation from
  the membrane. This dissociation requires phosphorylation of the TCRζ immunoreceptor tyrosine-based
  activation motifs by lymphocyte cell-specificprotein tyrosine kinase (Lck) but not ζ-chain-associated
  protein kinase 70 binding. Mutations of the TCRζ BRS motifs that disrupt this membrane association attenuate
  proximal and distal responses induced by TCR engagement. These mutations appear to alter the localization of
  TCRζ with respect to Lck as well as the mobility of the TCR complex. This study reveals that tyrosine
  phosphorylation of the TCRζ cytoplasmic domain regulates its association with the plasma membrane and
  highlights the functional importance of TCRζ BRS motifs.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 560

- IT     : Le risposte immunitarie portano allo sviluppo di cellule Th17 infiammatorie e di iTreg
  antinfiammatorie.
- IT->EN : Immune responses lead to the development of inflammatory Th17 cells and anti-inflammatory iTregs.
- EN     : Immune responses result in the development of inflammatory Th17 cells and anti-inflammatory iTregs.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Proinflammatory cytokines underlying the inflammation of Crohn's disease..
  Proinflammatory cytokines underlying the inflammation of Crohn's disease. PURPOSE OF REVIEW To encapsulate
  our current understanding of the proinflammatory cytokines responsible for the inflammation underlying
  Crohn's disease and the prospect of using this information to devise therapy for this condition based on
  inhibition of these cytokines. RECENT FINDINGS Current research is shedding new light on the role of both T
  helper cell (Th)1 and Th17 responses in the pathogenesis of Crohn's disease. Initial studies conducted a
  decade ago highlighted the view that Crohn's disease inflammation is caused by an interleukin-12-driven Th1
  response, which resulted in the generation of interferon-gamma, which then served as the main inflammatory
  mediator. In recent years, however, this view has been largely eclipsed by studies, conducted mainly in
  murine models, showing that a Th17 response is the main cause of Crohn's disease inflammation through the
  production of interleukin-17. Now, a somewhat more balanced view is emerging, which holds that interferon-
  gamma is still a major proinflammatory cytokine in Crohn's disease, although it may arise from both the Th1
  and Th17-mediated responses at different phases of the inflammatory process. SUMMARY The new findings
  continue to support the idea that anti-interleukin-12p40, an antibody that inhibits both the Th1 and Th17
  response, is logically the most potent anticytokine for the treatment of Crohn's disease.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 587

- IT     : Nei topi transgenici che esprimono la proteina fluorescente verde sotto il controllo del promotore
  di Sox2, meno del dieci per cento delle cellule fluorescenti colocalizza con i marcatori di proliferazione
  cellulare.
- IT->EN : In transgenic mice that express green fluorescent protein under the control of the Sox2 promoter,
  less than ten percent of fluorescent cells colocalyse with cell proliferation markers.
- EN     : In transgenic mice harboring green florescent protein under the control of the Sox2 promoter, less
  than ten percent of the cells with green florescent colocalize with cell proliferation markers.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: CONTRADICT
- ABSTRACT DECISIVO: Expression of green fluorescent protein in the ureteric bud of transgenic mice: a new
  tool for the analysis of ureteric bud morphogenesis.. Expression of green fluorescent protein in the
  ureteric bud of transgenic mice: a new tool for the analysis of ureteric bud morphogenesis. The growth and
  branching of the ureteric bud is a complex process that is ultimately responsible for the organization of
  the collecting duct system as well as the number of nephrons in the metanephric kidney. While the genes
  involved in the regulation of this process have begun to be elucidated, our understanding of the cellular
  and molecular basis of ureteric bud morphogenesis remains rudimentary. Furthermore, the timing and sequence
  of branching and elongation that gives rise to the collecting system of the kidney can only be inferred from
  retrospective staining or microdissection of fixed preparations. To aid in the investigation of these
  issues, we developed strains of transgenic mice in which a green fluorescent protein (GFP) is expressed in
  the ureteric bud under the control of the Hoxb7 promoter. In these mice, GFP is expressed in every branch of
  the ureteric bud throughout renal development, and in its derivative epithelia in the adult kidney. As GFP
  fluorescence can be easily visualized in living tissue, this allows the dynamic pattern of ureteric bud
  growth and branching to be followed over several days when the kidneys are cultured in vitro. Using confocal
  microscopy, branching of the ureteric bud in all three dimensions can be analyzed. These mice represent an
  extremely powerful tool to characterize the normal patterns of ureteric bud morphogenesis and to investigate
  the response of the bud to growth factors, matrix elements, and other agents that regulate its growth and
  branching.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 660

- IT     : L'ivermectina è usata per trattare l'oncocercosi.
- IT->EN : Ivermectin is used to treat oncocercosis.
- EN     : Ivermectin is used to treat onchocerciasis.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Epithelial to Mesenchymal Transition by TGFβ-1 Induction Increases Stemness
  Characteristics in Primary Non Small Cell Lung Cancer Cell Line. Epithelial to Mesenchymal Transition by
  TGFβ-1 Induction Increases Stemness Characteristics in Primary Non Small Cell Lung Cancer Cell Line
  BACKGROUND Cancer Stem Cells (CSCs) hypothesis asserts that only a small subset of cells within a tumour is
  capable of both tumour initiation and sustainment. The Epithelial-Mesenchymal Transition (EMT) is an
  embryonic developmental program that is often activated during cancer invasion and metastasis. The aim of
  this study is to shed light on the relationship between EMT and CSCs by using LC31 lung cancer primary cell
  line. MATERIALS AND METHODS A549 and LC31 cell lines were treated with 2 ng/ml TGFβ-1 for 30 days, and 80
  days, respectively. To evaluate EMT, morphological changes were assessed by light microscopy,
  immunofluorescence and cytometry for following markers: cytokeratins, e-cadherin, CD326 (epithelial markers)
  and CD90, and vimentin (mesenchymal markers). Moreover, RT-PCR for Slug, Twist and β-catenin genes were
  performed. On TGFβ-1 treated and untreated LC31 cell lines, we performed stemness tests such as
  pneumospheres growth and stem markers expression such as Oct4, Nanog, Sox2, c-kit and CD133. Western Blot
  for CD133 and tumorigenicity assays using NOD/SCID mice were performed. RESULTS TGFβ-1 treated LC31 cell
  line lost its epithelial morphology assuming a fibroblast-like appearance. The same results were obtained
  for the A549 cell line (as control). Immunofluorescence and cytometry showed up-regulation of vimentin and
  CD90 and down-regulation of cytocheratin, e-cadherin and CD326 in TGFβ-1 treated LC31 and A549 cell lines.
  Slug, Twist and β-catenin m-RNA transcripts were up-regulated in TGFβ-1 treated LC31 cell line confirming
  EMT. This cell line showed also over-expression of Oct4, Nanog, Sox2 and CD133, all genes of stemness. In
  addition, in TGFβ-1 treated LC31 cell line, an increased pneumosphere-forming capacity and tumours-forming
  ability in NOD/SCID mice were detectable. CONCLUSIONS The induction of EMT by TGFβ-1 exposure, in primary
  lung cancer cell line results in the acquisition of mesenchymal profile and in the expression of stem cell
  markers.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 775

- IT     : I topi con difetti nella DNA polimerasi I (polI) mostrano una maggiore sensibilità alle radiazioni
  ionizzanti (IR).
- IT->EN : Mice with defects in DNA polymerase I (poles) show increased sensitivity to ionizing radiation
  (IR).
- EN     : Mice defective for deoxyribonucleic acid (DNA) polymerase I (polI) reveal increased sensitivity to
  ionizing radiation (IR).
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: The DNA polymerase λ is required for the repair of non-compatible DNA double strand
  breaks by NHEJ in mammalian cells. The DNA polymerase λ is required for the repair of non-compatible DNA
  double strand breaks by NHEJ in mammalian cells DNA polymerase lambda (polλ) is a recently identified DNA
  polymerase whose cellular function remains elusive. Here we show, that polλ participates at the molecular
  level in a chromosomal context, in the repair of DNA double strand breaks (DSB) via non-homologous end
  joining (NHEJ) in mammalian cells. The expression of a catalytically inactive form of polλ (polλDN)
  decreases the frequency of NHEJ events in response to I-Sce-I-induced DSB whereas inactivated forms of its
  homologues polβ and polμ do not. Only events requiring DNA end processing before ligation are affected; this
  defect is associated with large deletions arising in the vicinity of the induced DSB. Furthermore, polλDN-
  expressing cells exhibit increased sensitization and genomic instability in response to ionizing radiation
  similar to that of NHEJ-defective cells. Our data support a requirement for polλ in repairing a subset of
  DSB in genomic DNA, thereby contributing to the maintenance of genetic stability mediated by the NHEJ
  pathway.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 800

- IT     : Modificare l'epigenoma nel cervello influisce sul normale processo di invecchiamento umano agendo
  su alcuni geni legati alla neurogenesi.
- IT->EN : Changing the epigenoma in the brain affects the normal process of human aging by acting on some
  genes related to neurogenesis.
- EN     : Modifying the epigenome in the brain affects the normal human aging process by affecting certain
  genes related to neurogenesis.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: DNA Methylation in the Human Cerebral Cortex Is Dynamically Regulated throughout the Life
  Span and Involves Differentiated Neurons. DNA Methylation in the Human Cerebral Cortex Is Dynamically
  Regulated throughout the Life Span and Involves Differentiated Neurons The role of DNA cytosine methylation,
  an epigenetic regulator of chromatin structure and function, during normal and pathological brain
  development and aging remains unclear. Here, we examined by MethyLight PCR the DNA methylation status at 50
  loci, encompassing primarily 5′ CpG islands of genes related to CNS growth and development, in temporal
  neocortex of 125 subjects ranging in age from 17 weeks of gestation to 104 years old. Two psychiatric
  disease cohorts—defined by chronic neurodegeneration (Alzheimer's) or lack thereof (schizophrenia)—were
  included. A robust and progressive rise in DNA methylation levels across the lifespan was observed for 8/50
  loci (GABRA2, GAD1, HOXA1, NEUROD1, NEUROD2, PGR, STK11, SYK) typically in conjunction with declining levels
  of the corresponding mRNAs. Another 16 loci were defined by a sharp rise in DNA methylation levels within
  the first few months or years after birth. Disease-associated changes were limited to 2/50 loci in the
  Alzheimer's cohort, which appeared to reflect an acceleration of the age-related change in normal brain.
  Additionally, methylation studies on sorted nuclei provided evidence for bidirectional methylation events in
  cortical neurons during the transition from childhood to advanced age, as reflected by significant increases
  at 3, and a decrease at 1 of 10 loci. Furthermore, the DNMT3a de novo DNA methyl-transferase was expressed
  across all ages, including a subset of neurons residing in layers III and V of the mature cortex. Therefore,
  DNA methylation is dynamically regulated in the human cerebral cortex throughout the lifespan, involves
  differentiated neurons, and affects a substantial portion of genes predominantly by an age-related increase.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 830

- IT     : In Drosophila, NF2 (Merlin) causa la fosforilazione e il conseguente sequestro citoplasmatico di
  YAP attivando le chinasi LATS1/2.
- IT->EN : In Drosophila, NF2 (Merlin) causes phosphorication and subsequent cytoplasmic seizure of YAP by
  activating the LATS1/2 kinases.
- EN     : NF2 (Merlin) causes phosphorylation and subsequent cytoplasmic sequestration of YAP in Drosophila
  by activating LATS1/2 kinases.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Mechanosignaling through YAP and TAZ drives fibroblast activation and fibrosis..
  Mechanosignaling through YAP and TAZ drives fibroblast activation and fibrosis. Pathological fibrosis is
  driven by a feedback loop in which the fibrotic extracellular matrix is both a cause and consequence of
  fibroblast activation. However, the molecular mechanisms underlying this process remain poorly understood.
  Here we identify yes-associated protein (YAP) (homolog of drosophila Yki) and transcriptional coactivator
  with PDZ-binding motif (TAZ) (also known as Wwtr1), transcriptional effectors of the Hippo pathway, as key
  matrix stiffness-regulated coordinators of fibroblast activation and matrix synthesis. YAP and TAZ are
  prominently expressed in fibrotic but not healthy lung tissue, with particularly pronounced nuclear
  expression of TAZ in spindle-shaped fibroblastic cells. In culture, both YAP and TAZ accumulate in the
  nuclei of fibroblasts grown on pathologically stiff matrices but not physiologically compliant matrices.
  Knockdown of YAP and TAZ together in vitro attenuates key fibroblast functions, including matrix synthesis,
  contraction, and proliferation, and does so exclusively on pathologically stiff matrices. Profibrotic
  effects of YAP and TAZ operate, in part, through their transcriptional target plasminogen activator
  inhibitor-1, which is regulated by matrix stiffness independent of transforming growth factor-β signaling.
  Immortalized fibroblasts conditionally expressing active YAP or TAZ mutant proteins overcome soft matrix
  limitations on growth and promote fibrosis when adoptively transferred to the murine lung, demonstrating the
  ability of fibroblast YAP/TAZ activation to drive a profibrotic response in vivo. Together, these results
  identify YAP and TAZ as mechanoactivated coordinators of the matrix-driven feedback loop that amplifies and
  sustains fibrosis.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 870

- IT     : L'obesità peggiora la qualità della vita.
- IT->EN : Obesity worsens the quality of life.
- EN     : Obesity decreases life quality.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Psychological Outcome 4 Years after Restrictive Bariatric Surgery. Psychological Outcome
  4 Years after Restrictive Bariatric Surgery Extreme obesity is associated with severe psychiatric and
  somatic comorbidity and impairment of psychosocial functioning. Bariatric surgery is the most effective
  treatment not only with regard to weight loss but also with obesity-associated illnesses. Health-related
  psychological and psychosocial variables have been increasingly considered as important outcome variables of
  bariatric surgery. However, the long-term impact of bariatric surgery on psychological and psychosocial
  functioning is largely unclear. The aim of this study was to evaluate the relationship between the course of
  weight and psychological variables including depression, anxiety, health-related quality of life (HRQOL),
  and self-esteem up to 4 years after obesity surgery. By standardized questionnaires prior to (T1) and 1 year
  (T2), 2 years (T3), and 4 years (T4) after surgery, 148 patients (47 males (31.8 %), 101 females (68.2 %),
  mean age 38.8 ± 10.2 years) were assessed. On average, participants lost 24.6 % of their initial weight 1
  year after surgery, 25.1 % after 2 years, and 22.3 % after 4 years. Statistical analysis revealed
  significant improvements in depressive symptoms, physical dimension of quality of life, and self-esteem with
  peak improvements 1 year after surgery. These improvements were largely maintained. Significant correlations
  between weight loss and improvements in depression, physical aspects of HRQOL (T2, T3, and T4), and self-
  esteem (T3) were observed. Corresponding to the considerable weight loss after bariatric surgery, important
  aspects of mental health improved significantly during the 4-year follow-up period. However, parallel to
  weight regain, psychological improvements showed a slow but not significant decline over time.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 913

- IT     : I PPAR-RXR sono inibiti dai ligandi dei PPAR.
- IT->EN : PPAR-RXRs are inhibited by PPAR ligands.
- EN     : PPAR-RXRs are inhibited by PPAR ligands.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: SUPPORT
- ABSTRACT DECISIVO: Up-regulation of PPAR-gamma mRNA expression in the liver of obese patients: an additional
  reinforcing lipogenic mechanism to SREBP-1c induction.. Up-regulation of PPAR-gamma mRNA expression in the
  liver of obese patients: an additional reinforcing lipogenic mechanism to SREBP-1c induction. INTRODUCTION
  Triglyceride accumulation in the liver is an early feature in the development of nonalcoholic fatty liver
  disease (NAFLD) associated with human obesity, which is a multifactorial syndrome and whose underlying
  mechanisms are beginning to be understood. OBJECTIVES Liver peroxisome proliferator-activated receptor-γ
  (PPAR-γ) mRNA expression was measured as a signaling mechanism related to steatosis in obese patients with
  NAFLD. METHODS Liver PPAR-γ and sterol receptor element-binding protein 1c (SREBP-1c) mRNA (real-time RT-
  PCR), serum total adiponectin (RIA), and high molecular weight (HMW)-adiponectin (ELISA) levels, and insulin
  resistance (IR) evolution (homeostasis model assessment-IR) were determined in 22 obese NAFLD patients (16
  with steatosis and six with steatohepatitis) who underwent subtotal gastrectomy with gastrojejunal
  anastomosis in Roux-en-Y and 16 nonobese subjects who underwent laparoscopic cholecystectomy (controls).
  RESULTS Liver PPAR-γ mRNA levels were 112 and 188% higher (P < 0.05) than control values in obese patients
  with steatosis and steatohepatitis, respectively, who also exhibited 70 and 62% increases in those of
  SREBP-1c, concomitantly with IR and lower levels of serum total adiponectin and HMW-adiponectin (P < 0.05).
  Liver PPAR-γ expression showed positive associations with SREBP-1c mRNA levels (r = 0.86; P < 0.0001), serum
  insulin levels (r = 0.39; P < 0.01), and homeostasis model assessment-IR (r = 0.60; P < 0.0001), and
  negative correlations with total adiponectin (r = -0.37; P < 0.01) and HMW-adiponectin (r = -0.51; P <
  0.001) levels in serum. CONCLUSIONS PPAR-γ is up-regulated in the liver of obese patients with NAFLD,
  representing an additional reinforcing lipogenic mechanism to SREBP-1c induction in the development of
  hepatic steatosis.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 956

- IT     : L'accoppiamento pleiotropico di GLP-1R agli effettori intracellulari promuove profili distinti di
  segnalazione cellulare.
- IT->EN : The pleiotropic coupling of GLP-1R to intracellular effectors promotes distinct cellular signalling
  profiles.
- EN     : Pleiotropic coupling of GLP-1R to intracellular effectors promotes distinct profiles of cellular
  signaling.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: CONTRADICT
- ABSTRACT DECISIVO: Genetic variability in GLP-1 receptor is associated with inter-individual differences in
  weight lowering potential of liraglutide in obese women with PCOS: a pilot study. Genetic variability in
  GLP-1 receptor is associated with inter-individual differences in weight lowering potential of liraglutide
  in obese women with PCOS: a pilot study The weight lowering potential of glucagon-like peptide 1 (GLP-1)
  receptor agonists (RAs) is inter-individually different and clinically unpredictable. The potential role of
  genetic variability of GLP-1R on body weight response to GLP-1 RAs in obese women with polycystic ovary
  syndrome (PCOS) has not yet been evaluated. Fifty-seven obese women with PCOS (aged 30.7 ± 7.0, BMI 38.6 ±
  5.3 kg/m2) were assigned to liraglutide 1.2 mg QD s.c. for 12 weeks and classified as strong responders
  regarding weight loss if they lost 5 % or more of their initial body weight. They were genotyped for common
  GLP-1R single nucleotide polymorphisms (SNPs) rs6923761 and rs10305420. Changes of measures of obesity were
  measured before and at the end of the treatment. Twenty out of 57 subjects were strong responders and lost
  7.38 ± 1.74 compared to 2.11 ± 2.17 kg lost in poor responders. Carriers of at least one polymorphic
  rs10305420 allele had poor treatment response compared to carriers of two wild type alleles (OR = 0.27, 95 %
  CI = 0.09–0.85, P = 0.025). Carriers of at least one polymorphic rs6923761 allele tended to have stronger
  treatment response compared to carriers of two wild type alleles (OR = 3.06, 95 % CI = 0.96–9.74, P =
  0.058). Fasting glucose and glucose after oral glucose tolerance test (OGTT) comparably decreased in both
  groups when compared to baseline, whereas no within treatment differences were found in androgen profile.
  Gastrointestinal adverse events were transit and balanced between strong and poor responders. GLP-1R
  rs10305420 polymorphism explained some of the inter-individual differences in response to liraglutide
  regarding weight loss in obese PCOS women.

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

### verification 1332

- IT     : Il fattore di necrosi tumorale alfa (TNF-α) e l'interleuchina-1 (IL-1) sono citochine pro-
  infiammatorie che inibiscono IL-6 e IL-10.
- IT->EN : The tumour necrosis factor alpha (TNF-α) and interleukin-1 (IL-1) are pro-inflammatory cytokines
  that inhibit IL-6 and IL-10.
- EN     : Tumor necrosis factor alpha (TNF-α) and interleukin-1 (IL-1) are pro-inflammatory cytokines that
  inhibit IL-6 and IL-10.
- etichetta vera: NEI; verdetto con evidenza gold: NEI; verdetto della pipeline: CONTRADICT
- ABSTRACT DECISIVO: Downloaded from. Downloaded from Physical activity induces a subclinical inflammatory
  response, mediated in part by leukocytes, and manifested by elevated concentrations of circulating
  proinflammatory cytokines, including interleukin (IL)-1β, IL-6, and tumor necrosis factor-α (TNF-α).
  However, the source of the cytokines that appear during exercise remains unknown. In this study, we examined
  exercise-induced changes in plasma cytokine concentrations and their corresponding mRNA expression in
  peripheral blood mononuclear cells. Ten healthy [peak oxygen uptake = 48.8 ± 6.5 (SD) ml · kg−1 · min−1] but
  untrained men [age = 25 ± 5 (SD) yr] undertook 3 h of exercise (cycling and inclined walking) at 60–65% peak
  oxygen uptake. Circulating leukocyte subset counts were elevated during and 2 h postexercise but returned to
  normal within 24 h. Plasma concentrations of IL-1β, IL-6, and TNF-α peaked at the end of exercise and
  remained elevated at 2 h (IL-6) and up to 24 h (IL-1β and TNF-α) postexercise. Cytokine gene expression in
  circulating mononucl...

[q_decider_is_evidence] Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero una prova a favore o contro il claim? (y/n/?) -> n
nota:

