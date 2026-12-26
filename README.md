# Data Labeling Automatico con LLM e SPC per Processi Termochimici

## Panoramica
Questo repository accompagna il lavoro di tesi in Ingegneria Informatica, Biomedica e delle Telecomunicazioni (Università degli Studi di Napoli 'Parthenope') e analizza l'impiego dei **Large Language Models (LLM)** per automatizzare il data labeling di serie temporali grezze in processi industriali a fasi in ambito **Industria 4.0**.

La metodologia è validata sul caso di studio industriale del **processo di cementazione della Linea COFI**, nel rispetto dei vincoli normativi **SAE AMS 2750G**. I dati etichettati vengono utilizzati per calcolare i limiti del **Controllo Statistico di Processo (SPC)** da integrare nei sistemi **SCADA/PLC** per la diagnostica predittiva di anomalie e guasti.

## Metodologia e Architettura
1. **Ingegneria dei Dati:** pipeline di pre-elaborazione sulle telemetrie per mitigare le fasi operative (preriscaldo, cementazione, tempra in olio e rinvinimento), analisi di anomalie strumentali (*dropout* e *derive dello zero*) e selezione delle variabili fisiche più significative.
2. **Data Labeling con LLM (Prompt Engineering + RAG):** strategia incrementale di ottimizzazione dei prompt integrata con una base di conoscenza **Retrieval-Augmented Generation (RAG)** (manuali tecnici e vincoli di dominio) e supervisione **human-in-the-loop** per segmentare le fasi del trattamento (*preriscaldo, cementazione, tempra, rinvenimento*).
3. **Controllo Statistico di Processo (SPC):** rimozione degli eventi anomali storici, estrazione della baseline operativa nominale e calcolo automatico dei limiti **UCL/LCL** per allarmi multivariati specifici per fase.
4. **Evoluzione verso Multi-Agent System (MAS):** proposta architetturale in cui più LLM cooperano per interpretare gli allarmi SCADA e generare procedure di ripristino a supporto degli operatori, mantenendo la validazione finale dell'ingegnere.

## Struttura della Tesi
* **Capitolo 1:** Fondamenti di Industria 4.0, LLM, Prompt Engineering per il data labeling e paradigmi RAG su serie temporali.
* **Capitolo 2:** Dominio industriale di riferimento, fisica della cementazione (Linea COFI), architettura SCADA/PLC e criticità di sensoristica.
* **Capitolo 3:** Metodologia di ricerca, pipeline di pre-elaborazione e strategia additiva di ottimizzazione dei prompt.
* **Capitolo 4:** Risultati sperimentali sui lotti storici, definizione delle regole SPC e transizione architetturale verso sistemi multi-agente.
