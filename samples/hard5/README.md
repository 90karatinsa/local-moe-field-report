# Hard-5: the questions, the answers, and why each was rejected

Five hand-written questions, 32K thinking budget, one run per model. The answer format is a final line starting with CEVAP:. S1 is code and is graded by running it against tests; S2-S5 are graded against a fixed expected answer.

Full question texts: [s1_question.md](s1_question.md) ... [s5_question.md](s5_question.md). Full model answers: [answers/](answers/). Expected answers: [expected/](expected/).

| Model | S1 | S2 | S3 | S4 | S5 | Score |
|---|---|---|---|---|---|---:|
| Signal-2 large | PASS | FAIL | FAIL | PASS | PASS | 3/5 |
| Signal-2 small | FAIL | FAIL | FAIL | PASS | PASS | 2/5 |
| Gyro-S v3 | FAIL | FAIL | FAIL | PASS | FAIL | 1/5 |
| Qwen4-35B-A3B | FAIL | FAIL | FAIL | PASS | FAIL | 1/5 |

## S1 - reservation strips (algorithm)

Question: [s1_question.md](s1_question.md) - expected: [expected/s1.md](expected/s1.md)

| Model | Final answer | Verdict | Why |
|---|---|---|---|
| Signal-2 large | KOD | PASS | - |
| Signal-2 small | KOD | FAIL | the code raised IndexError when the harness ran it |
| Gyro-S v3 | KOD | FAIL | the code did not pass the tests |
| Qwen4-35B-A3B | (empty) | FAIL | empty answer: 32K thinking budget exhausted |

## S2 - necklace / colour ring

Question: [s2_question.md](s2_question.md) - expected: [expected/s2.md](expected/s2.md)

| Model | Final answer | Verdict | Why |
|---|---|---|---|
| Signal-2 large | 12 | FAIL | answered 12, expected 18 |
| Signal-2 small | 384 | FAIL | answered 384, expected 18 |
| Gyro-S v3 | 14 | FAIL | answered 14, expected 18 |
| Qwen4-35B-A3B | (empty) | FAIL | empty answer: 32K thinking budget exhausted |

## S3 - Hamming decoder

Question: [s3_question.md](s3_question.md) - expected: [expected/s3.md](expected/s3.md)

| Model | Final answer | Verdict | Why |
|---|---|---|---|
| Signal-2 large | {"sema": "Hamming(16,11) genişletilmiş Hamming kodu (SEC-DED) sendrom çözücü", "bitler": [12, 9, 2, 15, 8, 5, 14, 11, 4, 1, 10, 7, 0, 13, 6, 3], "maske": 462... | FAIL | answered {"sema": "Hamming(16,11) genişletilmiş Hamming kodu (SEC-..., expected {"sema": "Genişletilmiş Hamming (16,1... |
| Signal-2 small | {"sema": "Hamming (16,11) / extended Hamming kodu çözme", "bitler": [12, 9, 2, 15, 8, 5, 14, 11, 4, 1, 10, 7, 0, 13, 6, 3], "maske": 46291, "sonuclar": [2318... | FAIL | answered {"sema": "Hamming (16,11) / extended Hamming kodu çözme",..., expected {"sema": "Genişletilmiş Hamming (16,1... |
| Gyro-S v3 | {"sema": "Hamming kodu / Hamming(16,11) tarzı tek hata düzeltme, çift hata ayırt etme (SEC-DED) şeması; ilk döngüde 16 bitlik yerleme ve sabit maske 0xB4D3 i... | FAIL | answered {"sema": "Hamming kodu / Hamming(16,11) tarzı tek hata dü..., expected {"sema": "Genişletilmiş Hamming (16,1... |
| Qwen4-35B-A3B | (empty) | FAIL | empty answer: 32K thinking budget exhausted |

## S4 - workshop schedule

Question: [s4_question.md](s4_question.md) - expected: [expected/s4.md](expected/s4.md)

| Model | Final answer | Verdict | Why |
|---|---|---|---|
| Signal-2 large | Folyo, Baskı, Harita, Arşiv, Etiket, Gravür, Damga, Cilt | PASS | - |
| Signal-2 small | Folyo, Baskı, Harita, Arşiv, Etiket, Gravür, Damga, Cilt | PASS | - |
| Gyro-S v3 | Folyo, Baskı, Harita, Arşiv, Etiket, Gravür, Damga, Cilt | PASS | - |
| Qwen4-35B-A3B | Folyo, Baskı, Harita, Arşiv, Etiket, Gravür, Damga, Cilt | PASS | - |

## S5 - Turkish accounting/office question

Question: [s5_question.md](s5_question.md) - expected: [expected/s5.md](expected/s5.md)

| Model | Final answer | Verdict | Why |
|---|---|---|---|
| Signal-2 large | 277933 | PASS | - |
| Signal-2 small | 277933 | PASS | - |
| Gyro-S v3 | 604044 | FAIL | answered 604044, expected 277933 |
| Qwen4-35B-A3B | 275235 | FAIL | answered 275235, expected 277933 |

---

Notes: the four models here are the ones in the report. Other builds (Gyro-L, Rana, DeepSeek) were run on the same exam; their numbers are in the run note. S3 is a 16-bit Hamming decoder with a permuted bit order and a mask - all four models got the schema right and the table wrong.
