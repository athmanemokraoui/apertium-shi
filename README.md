# apertium-shi

Apertium monolingual morphological analyzer and generator for **Tachelhit** (`Taclḥit` / `ⵜⴰⵛⵍⵃⵉⵜ`, ISO 639-3: `shi`).

## Design & Script Policy

- **Language family separation**: Tachelhit has its own ISO 639-3 repository (`apertium-shi`), aligned with the shared `amazigh-tagset-v1` conventions.
- **Default script (`shi_Latn`)**: Latin orthography (UTF-8 NFC).
- **Optional future script (`shi_Tfng`)**: Neo-Tifinagh will be supported as a separate `Latn ↔ Tfng` transducer mode without duplicating the morphological core.
- **Data hygiene**: Only verified, attested forms and tags are added; no invented lemmas or unverified imports.

## Prerequisites & Build

Install Apertium nightly build dependencies (on Debian/Ubuntu/Colab):

```bash
apt-get install -y apertium-all-dev libcg3-dev lexd
```

Build and run a quick smoke test:

```bash
./autogen.sh
make -j$(nproc)
echo "Hello." | apertium -d . shi-morph
```

## Sources & Corpora

| Resource | Type | Size / Coverage | Script(s) | Notes & Caveats |
| --- | --- | --- | --- | --- |
| [abdelhaqueidali/Tashelhit-Tifinagh-Latin-Parallel-Tatoeba-Dataset](https://huggingface.co/datasets/abdelhaqueidali/Tashelhit-Tifinagh-Latin-Parallel-Tatoeba-Dataset) | Parallel sentences (Tatoeba `shi`) | `shi_tifinagh`: 22.7k rows; `en_shi_tifinagh`: 21.4k rows | `shi_Latn`, `shi_Tfng`, `en` | Tifinagh side is generated algorithmically from Tatoeba Latin text; raw Tatoeba spelling variation is preserved. |
| [Tamazight-NLP/English-Tashlhit-Dictionary](https://huggingface.co/datasets/Tamazight-NLP/English-Tashlhit-Dictionary) | Bilingual dictionary & examples | 8,629 English headwords; 50,204 translations; 45,943 example sentences | `shi_Latn`, `shi_Tfng`, `en` | Includes a `needs_review` filter flag; check the repository's custom license (`other`) before redistribution. |
| [DATASHI (LREC 2026)](https://aclanthology.org/2026.lrec-1.153.pdf) · [arXiv HTML](https://arxiv.org/html/2603.21571v1) | Parallel EN–Tashlhiyt orthography normalization corpus | 3,160 EN types; 7,261 non-standard `shi` types (standardized subset included) | Non-standard & standardized `shi_Latn`, `en` | Useful for mapping informal spelling/digit conventions to standardized Latin orthography. |
| [Tachelhiyt–Darija Speech Corpus (ICNLSP 2025)](https://aclanthology.org/2025.icnlsp-1.37.pdf) | Parallel speech corpus (Tachelhiyt–Moroccan Darija) | 2,772 audio segments (24 Amazigh, 11 Darija speakers) | Arabic-script transcripts (audio at 16 kHz) | Academic/research use; transcripts are in Arabic script. |
| [Tachelhit Wikipedia (`shi`)](https://shi.wikipedia.org/wiki/Tasna_Tamzwarut) | Encyclopedia (CC BY-SA 4.0) | ~10,899 articles | `shi_Latn` | Good source for monolingual coverage testing and attested vocabulary. |
| [Tamazight-NLP (Hugging Face)](https://huggingface.co/Tamazight-NLP) | Community hub (datasets & tools) | Hosts `Weblate-Translations`, `1002-Amazigh-Proverbs`, `ircam-conjugations`, `ircam-dglai`; coordinates Lingua Libre & Tatoeba | Mixed (`Latn` / `Tfng`) | Filter strictly to `shi` before importing to avoid mixing Amazigh languages. |
| `michsethowusu/english-tachelhit_sentence-pairs_mt560` ([MT650 collection](https://huggingface.co/collections/michsethowusu/african-english-parallel-sentences-mt650)) | Parallel sentences (`en`–`shi`) | 15.3k rows | `shi_Latn`, `en` | **Use with caution**: flagged in Hugging Face issue #1 (`abdelhaqueidali`) as contaminated. Verify and deduplicate before any evaluation use. |

## Related Repositories

- [`apertium-kab`](https://github.com/athmanemokraoui/apertium-kab) — Kabyle (`kab`)
- [`apertium-shy`](https://github.com/athmanemokraoui/apertium-shy) — Tachawit (`shy`)
- [`apertium-rif`](https://github.com/athmanemokraoui/apertium-rif) — Tarifit (`rif`)

## License

GPL-3.0-or-later
