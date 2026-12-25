# What step two has to fill, and what it cannot check yet

Companion to `docs/exam-syllabus-alignment.md`, which records what the alignment pass changed.
This file lists what is still missing so the next session does not have to rediscover it.

Written against the corpus on branch `content/saq-laq-syllabus-20261225` (base b1d512a).
"Written question" means a `saq` or `laq` entry in an assessment set's `written[]`. Viva is not
counted; MCQ is the explanation pass's business.

## 1. Topics with no written question at all

A topic is listed when no set linked to it carries a single SAQ or LAQ. "Row" is its Table 6 F
row number in that paper - the row its flags came from; a plus sign means the curriculum node
merges two syllabus rows, so either row can supply the question. "Flags" is MCQ/SAQ/LAQ as
Y/N. A topic reading `Y/N/N` is MCQ-only: it can never leave this list, and is called out
separately rather than counted as a gap.

### AyUG-AT - 17 topics that should carry a written question, 0 that cannot

| Paper | Row | Topic (node) | Flags | Sets linked |
|---|---|---|---|---|
| I | 2 | Visha Chikitsa (Management of Poisoning) | Y/Y/Y | 0 |
| I | 3 | Vishakta aahara pariksha and Viruddha ahara | Y/Y/N | 0 |
| I | 4 | Garavisha and Dooshivisha | Y/Y/Y | 0 |
| I | 6+18 | Environmental Toxicology / Personal identity | Y/Y/Y | 0 |
| I | 7 | Dermatological manifestations of visha/poisons | Y/Y/N | 0 |
| I | 8 | Therapeutic utility of Agada yoga | Y/Y/N | 0 |
| I | 9 | Sthavara visha – Poisons of Plant origin | Y/Y/Y | 0 |
| I | 12+10 | Kritrima visha / Sthavara Visha – Poisons of Metallic orig | Y/Y/Y | 0 |
| I | 13 | Substances of abuse | Y/Y/Y | 0 |
| I | 14 | Agada Tantra perspectives on cancer | Y/Y/N | 0 |
| I | 16+15 | Vaidya sadvritta and duties/responsibilities of medical pr | Y/Y/N | 1 |
| I | 17+21 | Legal Procedures / Injury | Y/Y/Y | 0 |
| I | 20 | Asphyxial deaths | Y/Y/Y | 0 |
| I | 22+19 | Pregnancy, delivery and abortion / Thanatology | Y/Y/Y | 0 |
| I | 23 | Sexual offences | Y/Y/N | 0 |
| I | 24+25 | Forensic psychiatry / Forensic science laboratory | Y/Y/N | 0 |
| I | 26 | Laws, Acts, Rules and Regulations | Y/Y/N | 0 |

### AyUG-DG - 8 topics that should carry a written question, 12 that cannot

| Paper | Row | Topic (node) | Flags | Sets linked |
|---|---|---|---|---|
| I | 2 | Dravya | Y/Y/N | 0 |
| I | 3 | Guna | Y/N/Y | 0 |
| I | 4 | Rasa | Y/N/Y | 0 |
| I | 6 | Virya | Y/Y/N | 0 |
| I | 7 | Prabhava | N/Y/N | 0 |
| I | 9 | Karma | Y/N/Y | 0 |
| I | 10 | Karmas of Dashemani Gana | N/Y/N | 0 |
| I | 12 | Mishraka Gana | Y/Y/N | 0 |

MCQ-only, so no written question belongs here: Dravyaguna Vigyana (row 1); Interrelation of Rasa-Guna-Virya-Vipak (row 8); Nomenclature of dravya as per Nighantu (row 13); Prashasta Bheshaja, Bheshaja Pariksha  (row 14); Dravyasangrahana and Drug collection m (row 15); GCP (Good cultivation practices), seed (row 16); Abhava Pratinidhi Dravya (substitutes) (row 17); Classifications and techniques of aque (row 18); Adverse drug reaction and Pharmacovigi (row 19); NMPB, CCRAS, API, GCTM and PCIMH (row 20); Vrikshayurveda and Ethno-medicine (row 21); Network pharmacology and Bioinformatic (row 22).

### AyUG-RB - 21 topics that should carry a written question, 1 that cannot

| Paper | Row | Topic (node) | Flags | Sets linked |
|---|---|---|---|---|
| I | 3 | Adharbhuta Siddhanta (Application of fundamental principle | Y/Y/N | 0 |
| I | 4 | Yantropakaranani-I (Equipments and machineries) | Y/Y/N | 0 |
| I | 5 | Yantropakaranani-II (Equipments, fuel and Heating Devices) | Y/Y/N | 0 |
| I | 6 | Kalpana Nirmana I (Primary & Secondary dosage forms) | Y/Y/Y | 0 |
| I | 8 | Rasa Dravya Parichaya-I | Y/Y/Y | 0 |
| I | 9 | Rasa Dravya Parichaya-II | Y/Y/N | 0 |
| I | 11 | Kalpana Nirman-III (Method of Preparation of different dos | Y/Y/Y | 0 |
| I | 12 | Chaturvidha Rasayana | Y/Y/Y | 0 |
| I | 13 | Current and emerging trend in Ayurvedic pharmaceuticals | N/Y/N | 0 |
| I | 14 | GMP (Schedule T) & Regulatory aspects of Ayurvedic drugs | Y/Y/N | 0 |
| II | 15 | Aushadhi Prayoga Vigyana | Y/Y/N | 0 |
| II | 16 | Single drug (Herbal & Mineral) | Y/Y/Y | 0 |
| II | 17 | Single drug (Bhasma, Shuddha & Pishti) | Y/Y/Y | 0 |
| II | 18 | Aushadhi Kalpa-I (Compound formulations) | Y/Y/Y | 0 |
| II | 19 | Aushadhi Kalpa-II (Compound Drugs/Formulations) | Y/Y/Y | 0 |
| II | 21 | Nutraceuticals | Y/Y/N | 0 |
| II | 22 | Anupana Prayoga for Aushadhi Kalpa | Y/Y/N | 0 |
| II | 23 | Aushadhi Prayoga Marga | Y/Y/Y | 0 |
| II | 24 | Rational prescription along with safe dispensing of Ayurve | N/Y/N | 0 |
| II | 25 | Traditional & Local health Practices | N/Y/N | 0 |
| II | 26 | Pharmacovigilance for Ayurveda drugs | Y/Y/N | 0 |

MCQ-only, so no written question belongs here: Rasadravya Parichaya-III (row 10).

### AyUG-RN - 27 topics that should carry a written question, 2 that cannot

| Paper | Row | Topic (node) | Flags | Sets linked |
|---|---|---|---|---|
| I | 1 | Roga nidana – Pathophysiology and clinical diagnosis | N/Y/N | 1 |
| I | 2 | Pareeksha | Y/Y/Y | 0 |
| I | 3 | Methods of Rogi pareeksha | N/Y/Y | 0 |
| I | 4 | Sapeksha nidana - Vyavacchedaka nidana | N/Y/Y | 0 |
| I | 5 | Upashaya/ Anupashaya | Y/Y/N | 0 |
| I | 6 | Dosha Vikriti | Y/Y/Y | 0 |
| I | 7 | Doshagati and Rogamarga | Y/Y/Y | 0 |
| I | 8 | Srotodushti | Y/Y/Y | 0 |
| I | 9 | Concept of Ama | Y/Y/Y | 1 |
| I | 10 | Assessment of Ama | Y/Y/N | 0 |
| I | 11 | Sthana samshraya – Poorvaroopa | N/Y/Y | 0 |
| I | 12 | Dushya dushti | Y/Y/Y | 0 |
| I | 13 | Samprapti | N/Y/Y | 0 |
| I | 14 | Rupa | Y/Y/Y | 0 |
| I | 15 | Vyadhinamakarana | Y/Y/N | 0 |
| I | 16 | Vyadhi | Y/Y/Y | 0 |
| I | 17 | Ashtanindita (Endocrine disorders) | Y/Y/N | 1 |
| I | 18 | Janapadodhwamsa vikara (Pandemic disorders) | Y/Y/N | 1 |
| I | 19 | Nidanarthakara Vyadhi, Vyadhisankara | Y/Y/N | 0 |
| I | 20 | Vyadhikshamatva | Y/Y/Y | 1 |
| I | 21 | Rogi bala Pareeksha | Y/Y/N | 1 |
| I | 22 | Dhatu Paka | Y/Y/Y | 1 |
| I | 23 | Infection and Nutritional disorders | Y/Y/N | 1 |
| I | 24 | Upadrava | Y/Y/N | 0 |
| I | 26 | Vyadhi bala pareeksha | Y/Y/N | 1 |
| I | 27 | Sadhyasadhyatva – Prognosis | Y/Y/N | 0 |
| II | 29 | Vyadhi Vigyan – Systemic disorders by Srotas (NCISM topics | Y/Y/Y | 1 |

MCQ-only, so no written question belongs here: Arishta (row 25); Digital health and Artificial intellig (row 28).

### AyUG-RS - 0 topics that should carry a written question, 1 that cannot


MCQ-only, so no written question belongs here: Pramana Sharira (row 1).

### AyUG-SA1 - 26 topics that should carry a written question, 1 that cannot

| Paper | Row | Topic (node) | Flags | Sets linked |
|---|---|---|---|---|
| I | 2 | Ayushkamiya Adhyaya | Y/Y/Y | 1 |
| I | 3 | AH Su.2 Dinacharya Adhyaya | Y/Y/Y | 1 |
| I | 4 | AH Su.3 Rutucarya Adhyaya | Y/Y/Y | 1 |
| I | 5 | AH Su.4 Roganutpadaniya Adhyaya | Y/Y/Y | 1 |
| I | 6 | AH Su.5 Dravadravya Vijnaniya Adhyaya | N/Y/N | 1 |
| I | 7 | AH Su.6 Annaswaroopa Vijnaneeya Adhyaya | N/Y/N | 1 |
| I | 8 | AH Su.7 Annaraksha Adhyaya | N/Y/N | 1 |
| I | 9 | AH Su.8 Matrashitiya Adhyaya | Y/Y/Y | 1 |
| I | 10 | AH Su.9 Dravyaadi Vijnaniya Adhyaya | Y/Y/Y | 1 |
| I | 11 | AH Su.10 Rasabhediya Adhyaya | Y/Y/Y | 1 |
| I | 12 | AH Su.11 Doshadi Vijnaniya Adhyaya | Y/Y/Y | 1 |
| I | 13 | AH Su.12 Doshabhediya Adhyaya | Y/Y/Y | 1 |
| I | 14 | AH Su.13 Doshopakramaniya Adhyaya | Y/Y/Y | 1 |
| I | 15 | AH Su.14 Dvividhopakramaniya Adhyaya | Y/Y/Y | 1 |
| I | 17 | Ch Su.1 Deerghanjiviteeya Adhyaya | Y/Y/Y | 1 |
| I | 18 | Ch Su.2 Apamarga Tanduliya Adhyaya | N/Y/N | 1 |
| I | 19 | Ch Su.3 Aragvadhiya Adhyaya | N/Y/N | 1 |
| I | 20 | Ch Su.4 Shadvirechana-shatashritiya Adhyaya | N/Y/N | 1 |
| I | 21 | Ch Su.5 Matrashiteeya Adhyaya | Y/Y/Y | 1 |
| I | 22 | Ch Su.6 Tasyashiteeya Adhyaya | Y/Y/Y | 1 |
| I | 23 | Ch Su.7 Naveganadharaniya Adhyaya | Y/Y/Y | 1 |
| I | 24 | Ch Su.8 Indriyopakramaniya Adhyaya | Y/Y/Y | 1 |
| I | 25 | Ch Su.9 Khuddakachatushpada Adhyaya | Y/Y/Y | 1 |
| I | 26 | Ch Su.10 Mahachatushpada Adhyaya | Y/Y/Y | 1 |
| I | 27 | Ch Su.11 Tisraishaniya Adhyaya | Y/Y/Y | 1 |
| I | 28 | Ch Su.12 Vatakalakaliya Adhyaya | Y/Y/Y | 1 |

MCQ-only, so no written question belongs here: AH Su.15 Shodhanadigana Sangraha Adhya (row 16).

### AyUG-SA2 - 42 topics that should carry a written question, 6 that cannot

| Paper | Row | Topic (node) | Flags | Sets linked |
|---|---|---|---|---|
| I | 2 | Sveda Adhyaya | Y/Y/Y | 0 |
| I | 3 | Upakalpaneeya Adhyaya | Y/Y/Y | 0 |
| I | 4 | Chikitsaprabhritiya Adhyaya | Y/Y/Y | 0 |
| I | 5 | Kiyantashiraseeya Adhyaya | Y/Y/Y | 0 |
| I | 6 | Trisotheeya Adhyaya | Y/Y/Y | 0 |
| I | 7 | Ashtodareeya Adhyaya | Y/Y/N | 0 |
| I | 8 | Maharoga Adhyaya | Y/Y/N | 0 |
| I | 9 | Ashtauninditeeya Adhyaya | Y/Y/Y | 0 |
| I | 11 | Santarpaneeya Adhyaya | Y/Y/Y | 0 |
| I | 12 | Vidhishoniteeya Adhyaya | Y/Y/Y | 0 |
| I | 13 | Yajjapurusheeya Adhyaya | Y/Y/Y | 0 |
| I | 14 | Atreyabhadrakaapyeeya Adhyaya | Y/Y/Y | 0 |
| I | 15 | Annapaana vidhi Adhyaya | Y/Y/N | 0 |
| I | 16 | Vividhashitapeeteeya Adhyaya | Y/Y/Y | 0 |
| I | 17 | Dashapraanaayataneeya Adhyaya | Y/Y/N | 0 |
| I | 18 | Arthedashamahamooleeya Adhyaya | Y/Y/Y | 0 |
| I | 20 | Raktapitta nidana Adhyaya | Y/Y/Y | 0 |
| I | 21 | Gulma nidana Adhyaya | Y/Y/N | 0 |
| I | 22 | Prameha nidana Adhyaya | Y/Y/Y | 0 |
| I | 23 | Kushta nidana Adhyaya | Y/Y/Y | 0 |
| I | 24 | Shosha nidana Adhyaya | Y/Y/Y | 0 |
| I | 25 | Unmada nidana Adhyaya | Y/Y/Y | 0 |
| I | 26 | Apasmara nidana Adhyaya | Y/Y/Y | 0 |
| I | 28 | Trividha kuksheeya Adhyaya | Y/Y/Y | 0 |
| I | 29 | Janapadodhwansaneeya Vimanam Adhyaya | Y/Y/Y | 0 |
| I | 30 | Trividha roga vishesha vijnyaneeya Adhyaya | Y/Y/Y | 0 |
| I | 31 | Sroto vimana Adhyaya | Y/Y/Y | 0 |
| I | 32 | Roganika vimana Adhyaya | Y/Y/Y | 0 |
| I | 33 | Vyadhita rupeeya vimana Adhyaya | Y/Y/Y | 0 |
| I | 34 | Rogabhishagjiteeyam Adhyaya | Y/Y/Y | 0 |
| I | 36 | Atulyagothreeyam Adhyaya | Y/Y/N | 0 |
| I | 37 | Khuddika garbhavakranti Adhyaya | Y/Y/N | 0 |
| I | 38 | Mahatee garbhavakranti Adhyaya | Y/Y/Y | 0 |
| I | 39 | Purushavichaya Shareera Adhyaya | Y/Y/N | 0 |
| I | 40 | Sareeravichaya Adhyaya | Y/Y/N | 0 |
| I | 41 | Sareerasankhya sareera Adhyaya | Y/Y/N | 0 |
| I | 42 | Jathisutreeya Adhyaya | Y/Y/N | 0 |
| I | 47 | Purvarupeeyam Indriyam Adhyaya | Y/Y/N | 0 |
| I | 49 | Pannarupiyam Indriyam Adhyaya | Y/Y/N | 0 |
| I | 52 | Sadyomaraneeyam Indriya Adhyaya | Y/Y/N | 0 |
| I | 53 | Anujyotiyam Indriya Adhyaya | Y/Y/N | 0 |
| I | 54 | Gomayachurniyam Indriya Adhyaya | Y/Y/N | 0 |

MCQ-only, so no written question belongs here: Pushpitakam Indriya Adhyaya (row 44); Parimarshaneeyam Indriyam Adhyaya (row 45); Indriyaneekam Indriya Adhyaya (row 46); Katamanisharireeyam Indriyam Adhyaya (row 48); Avakshiraseeyam Indriyam Adhyaya (row 50); Yasya shyavanimittiya Indriya Adhyaya (row 51).

### AyUG-SN-AI - 0 topics that should carry a written question, 1 that cannot


MCQ-only, so no written question belongs here: संस्कृतवर्णानाम् परिचयः (row 1).

**Totals: 141 topics that should carry a written question and carry none; 24 MCQ-only topics that should stay empty.**

## 2. Nodes with no flags, so step two cannot check what it writes

Syllabus topics that exist in Table 6 F but have no node in the curriculum, plus one row that is
a section header rather than a topic. Nothing written on them can be checked against the grid
until the nodes exist.

Three whole node sets are missing, so they do not even appear in the list below: Kriya Sharir's
Physiology half (Table 6 F Paper I Part B, 5 rows), Dravyaguna Paper II (3 rows) and Sanskrit
Paper II (Part A rows 1-4 plus Part B). Section 3 says how to add them. The nodes that do exist
but carry no flags:

- **AyUG-SA1** (year 1): `y1-sa1-1` Introduction to Samhita
- **AyUG-SN-AI** (year 1): `y1-snai1-10` प्रत्ययाः, `y1-snai1-11` विशेषण-विशेष्यम्, `y1-snai2-a` Sanskrit, `y1-snai2-b` Ayurved Itihas

Year 3 is different in kind: nine subjects and 276 topics with no grid and no content at all
(AyUG-KC, PK, ST, SL, PS, KB, SA3, EM, RM). Their syllabus PDFs were never fetched, so nothing
there can be checked or written against the syllabus until someone does that first. It is the
largest single gap in the corpus and it is untouched.

## 3. How to attach flags to the three missing node sets

Kriya Sharir's Physiology half (Table 6 F Paper I Part B, five rows - Physiology Homeostasis,
Respiratory, Gastrointestinal, Nervous, Endocrine, all Yes/Yes/Yes), Dravyaguna Paper II (three
rows: Bheshajavacharaniya Yes/No/No, then two Dravya Nama-Guna-Karma rows Yes/Yes/Yes) and
Sanskrit Paper II (Part A rows 1-4 plus Part B, cells merged in the PDF) each need the same three
steps. First, add the missing nodes as children of the paper node in the curriculum JSON:
`node_type: "unit"`, `code` = the Table 6 F row number, `name` = the row's topic name,
`status: "structure_ready"`, `source_locator: "6 F Distribution of theory examination"`, no
content ids. Second, set `exam_allowed` on each from its own row, reading a merged cell as the
union of the rows it spans and saying so in the commit message, never as a guess. Third, re-run
the grid check and confirm the new nodes appear as gaps rather than violations. Sanskrit Paper I
rows 10 and 11 need a cleaner copy of the PDF first: the extracted text puts the marks in the
wrong columns, and both were left unflagged rather than guessed. Adding nodes changes what the
app shows for those papers - empty chapters appear - so it belongs with step two, not in a
data-only commit.

## 4. How the two checks run

Both are in `packages/content/scripts/` and need nothing but Python 3:

- `check-exam-allowed.py` walks every assessment set, resolves its topic nodes through
  `content_refs` then `content_ids`, and reports a written question only when every linked node
  marks that type No, so a set spanning several topics is judged by whether any of them allows
  the type. On this branch it prints `0 violations; 87 written questions on sets with no flagged
  topic` - the 87 are the sets on nodes that carry no grid (SA1's introduction sets, DG's
  Bhavaprakasha set, the Sanskrit Paper II sets), which is what section 2 is about.
- `check-laq-labels.py` reports LAQ prompts with no verb in English or Hindi. On this branch it
  prints `0`.

A question on a topic that allows none of the written types is removed rather than re-typed, and
its prompt is logged in `docs/exam-syllabus-alignment.md` with the topic and its flags.
