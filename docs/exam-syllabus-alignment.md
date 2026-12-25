# SAQ / LAQ alignment with the NCISM syllabus

Working log for the pass that re-types or removes written questions so each set matches
Table 6 F ("Distribution of theory examination") of the subject's NCISM curriculum.

The grid lives on each curriculum node as `exam_allowed: {mcq, saq, laq}`, taken from Table 6 F
of the subject's syllabus PDF (ncismindia.org). A topic marked `No` for a type must not carry
that type. Node flags are the authority for every row below.

Kept separate from `exam-migration-skips.md`, which is the running log of the MCQ explanation
pass; both passes touch the same set files, so they keep separate records.

## Re-typed: question kept, kind changed to what the grid allows

| # | Subject | Set | Question | From | To | Topic (grid) |
|---|---|---|---|---|---|---|
| 1 | SW | sw.swasthavritta.set-1 | w01 | laq | saq | topic 1 Swastha and Swasthya (Yes/Yes/No) |
| 2 | SW | sw.swasthavritta.set-1 | w02 | laq | saq | topic 1 Swastha and Swasthya (Yes/Yes/No) |
| 3 | SW | sw.swasthavritta.set-3 | w01 | laq | saq | topic 18 Mother and Child health care (Yes/Yes/No) |
| 4 | SW | sw.swasthavritta.set-3 | w02 | laq | saq | topic 18 Mother and Child health care (Yes/Yes/No) |
| 5 | DG | dg.fundamentals.set-2 | w01 | laq | saq | topic 5 Vipaka (Yes/Yes/No) |

## Removed: no written type allowed on the topic

| # | Subject | Set | Question | Kind | Prompt | Topic (grid) |
|---|---|---|---|---|---|---|
| 1 | DG | dg.fundamentals.set-1 | w01 | laq | Define द्रव्यगुण विज्ञान. Describe the सप्त पदार्थ with their mutual relation. | topic 1 Dravyaguna Vigyana (Yes/No/No) |
| 2 | DG | dg.fundamentals.set-1 | w02 | saq | सप्त पदार्थ of द्रव्यगुण | topic 1 Dravyaguna Vigyana (Yes/No/No) |
| 3 | DG | dg.fundamentals.set-1 | w03 | saq | सामान्य–विशेष सिद्धान्त | topic 1 Dravyaguna Vigyana (Yes/No/No) |
| 4 | DG | dg.fundamentals.set-1 | w04 | saq | कर्म–वीर्य–अधिकरण–काल–उपाय–फल (च. सू. २६/१३) | topic 1 Dravyaguna Vigyana (Yes/No/No) |

## Running totals

- Re-typed: 5
- Removed: 4
