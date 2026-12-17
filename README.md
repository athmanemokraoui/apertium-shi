# apertium-shi

Monolingual Apertium morphological transducer and constraint grammar skeleton for **Tashelhit / Tachelhit** (`shi`, `shi_Latn`).

- **Tagset**: aligned with `amazigh-tagset-v1.md` (verbs & clitics `<pers><nb><genre>`, nouns `<genre><nb><état>`, `<pret_neg>` vs `<neg>`).
- **Script**: Latin (`shi_Latn`, UTF-8 NFC). Optional Neo-Tifinagh (`shi_Tfng`) via a separate `Latn <-> Tfng` transducer.
- **Candidate open corpora**: `abdelhaqueidali/Tashelhit-Tifinagh-Latin-Parallel-Tatoeba-Dataset`, `Tamazight-NLP/English-Tashlhit-Dictionary`, `michsethowusu/english-tachelhit_sentence-pairs_mt560`, DATASHI (2026).
- **License**: GPL-3.0-or-later.
- **Status**: Initial compilable skeleton (ready for verified corpus-backed entries).

## Build

./autogen.sh
make
