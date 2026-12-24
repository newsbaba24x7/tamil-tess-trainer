# Changelog

All notable changes to tamil-tess-trainer, newest first. Dates are in UTC.
Model releases are on the [Releases page](https://github.com/newsbaba24x7/tamil-tess-trainer/releases).

## Since v3.1.0 (documentation and website only, no model changes)

### 24 December 2026

- **Status page checked again.** The three pull requests to Tesseract are still open, with no conflicts and no
  review yet.

### 23 December 2026

- **Status page checked again.** The three pull requests to Tesseract are still open, with no conflicts and no
  review yet.

### 19 December 2026

- **Status page checked again.** The three pull requests to Tesseract are still open, with no conflicts and no
  review yet. The page now mentions the test results we posted on them on 10 December, and those posts of ours
  no longer show as "New activity".

### 10 December 2026

- **Corrected: tam_v3's real training lines.** tam_v3 was described as trained on 174,624 real scanned lines
  from 394 books and periodical issues, each shown once. The import step gave tam_v2's 24,445 lines (37 books)
  and the 150,179 new lines (357 books) the same file names, so the new lines overwrote tam_v2's: tam_v3 was
  trained on the 150,179 new lines, 24,445 of them twice, and did not see tam_v2's lines again. tam_v2 had been
  trained on those, so tam_v2 and tam_v3 together learned from 174,624 lines from 394 books. tam_v3's measured
  results do not change. The README, both model cards, the project page, the tam_v3 benchmark page,
  LICENSING.md and fonts.json now say so. `tam_v3-real-lines.jsonl.gz` still marks all 174,624 lines as
  `train`. tam_v3.1's 16,012 real lines come from both sets (12,397 from tam_v3's books, 3,615 from tam_v2's).
- **New: tam_v3.1 on tam_v3's other tests.** Whole pages, scanning resolution, RANLP 2025, the Tamil OCR
  Benchmark, rendered lines, handwriting and camera photos, run with Tesseract 5.5.4 on 23 November 2026, are on
  the [benchmark page](https://newsbaba24x7.github.io/tamil-tess-trainer/benchmarks/#more-tests), in RESULTS.md
  and in `models/tam_v3.1/results/more_tests_554.json` (totals only; `20_more_tests.py`). Where these pages said
  "not yet measured", they now give the results, including two losses: tam_best_v3.1 is worse than tam_v3 on
  RANLP 2025 (CER 1.21% against 0.80%) and worse than the stock model on pages shrunk to 72 DPI (18.15% against
  15.01%).
- **Clarified: headline figures.** "73% fewer character errors" was measured on cut-out real lines. The project
  page, the benchmark page and the status page now say so and give the whole-page figure: 49% fewer than the
  stock model, 6% fewer than tam_v3.
- **Corrected: tam_v3 at low resolution.** The README and tam_v3's model card called tam_v3 about level with the
  stock model at 72–96 DPI. On the scanning-resolution test it makes more errors at 72 DPI (22.64% against
  15.01% on 167 test pages, 43.20% against 36.22% on 45 old-book pages); they now say so.

### 25 November 2026

- **New status page.** [docs/status](https://newsbaba24x7.github.io/tamil-tess-trainer/status/) explains why
  tam_v3.1 should become Tesseract's Tamil model and shows where the three pull requests stand. The project
  page links to it.
- **Corrected: test fonts.** The 1,389 rendered test lines were described as using 6 fonts not used for
  training. 4 of the 6 were used to train tam_v2 and tam_v3, so only Uni Ila.Sundaram-20 and Latha are new
  to tam_v3.1. The model card, RESULTS.md, LICENSING.md, fonts.tsv, the benchmark page, the v3.1.0 release
  notes and the three pull request descriptions now say so. The model card, RESULTS.md, the release notes
  and the pull request descriptions also give scores on the 463 lines in those 2 fonts: tam_best_v3.1
  7.24% CER / 31.20% WER, stock `tam` (tessdata_best) 20.75% / 70.96%.
- **Corrected: font count.** tam_v3.1's training lines were rendered with 20 font files, not 23 (16 Tamil
  files, plus Noto Sans and Noto Serif Regular and Bold for English).
- **New: [models/tam_v3.1/fonts.json](models/tam_v3.1/fonts.json).** Every font style used to train or test
  tam_multifont, tam_v2, tam_v3 and tam_v3.1 (249 styles), with their licences and, where recorded, how
  many lines each one rendered.
- **Status page fix.** Our own edit of the pull request descriptions no longer shows as "New activity".
- **New: this changelog.**

### 22 November 2026

- README and MODEL_CARD.md present tam_v3.1 as the current model. tam_v3's model card moved to
  [models/tam_v3/README.md](models/tam_v3/README.md). NOTICE lists the tam_v3.1 sources.
- The project page shows tam_v3.1 as the current model, with one summary table.
- New benchmark page for tam_v3.1. The tam_v3 page moved to
  [docs/benchmarks/tam_v3](https://newsbaba24x7.github.io/tamil-tess-trainer/benchmarks/tam_v3/).
- tam_v3.1 documents updated after publication: real-test scores are also given as tam_v3's benchmark
  scores them (invisible characters dropped, quote and dash variants folded).

## v3.1.0 — 22 November 2026: tam_v3.1 (best, integer, fast)

- Three models, one for each Tesseract model repository: `tam_best_v3.1` (tessdata_best),
  `tam_v3.1` (tessdata, integer) and `tam_fast_v3.1` (tessdata_fast).
- Fine-tuned from tam_v3 with a cleaned character set, 16,012 of tam_v3's own real scanned lines and
  16,012 new rendered lines with Tamil numerals, English words and book punctuation.
- On 3,968 real test lines, tam_best_v3.1 scores 0.98% CER / 6.90% WER (stock `tam`: 9.38% / 61.95%,
  strict scoring). Scored as tam_v3's benchmark does (invisible characters dropped, quote and dash variants
  folded): 0.97% / 6.88% (stock `tam`: 3.56% / 21.16%).
- Pull requests opened to make it Tesseract's `tam` model in
  [tessdata_best](https://github.com/tesseract-ocr/tessdata_best/pull/89),
  [tessdata](https://github.com/tesseract-ocr/tessdata/pull/209) and
  [tessdata_fast](https://github.com/tesseract-ocr/tessdata_fast/pull/41).
- Benchmark page, 19–21 November: the Anuvaad Tamil model, handwriting and camera-photo tests, a new
  scanning-resolution test, and the version of each stock model. Rows wrongly labelled as the Ubuntu
  package model (they were tam_v2) were removed.

## v3.0.0 — 18 November 2026: tam_v3

- Fine-tuned from tam_v2 with 174,624 real scanned lines from 394 books and periodical issues proofread
  on Tamil Wikisource, the same 233 font styles as tam_v2, and Tamil Wikipedia text with English names.
- Training can run in sessions, with tools for long runs, and runs faster.
- New project page and benchmark page on GitHub Pages; BLEU, ANLS and METEOR scores for all models.

## v2.0.0 — 17 November 2026: tam_v2

- Fine-tuned from Tesseract's own `tam` with 233 font styles and 24,445 real scanned book lines proofread
  on Tamil Wikisource.
- The 233 font styles were recorded as openly licensed. A later review (22 November) found that some of
  these licences are unverified or differ from the records: see
  [models/tam_v3.1/LICENSING.md](models/tam_v3.1/LICENSING.md), section 3.
- First release of the trainer (tamtrain) in this repository.

## v2.0.0-research — 17 November 2026: tam_v2_research (non-commercial use only)

- Research model trained on fonts only (276 styles), including C-DAC GIST fonts licensed for
  non-commercial use, so the model is licensed CC BY-NC 4.0. It was the first of our models to beat
  stock `tam` on real scans.

## v1.0.0 — 17 November 2026: tam_multifont (research model)

- The first model trained with tamtrain, on fonts only (188 styles), published for comparison. It is no
  better than stock `tam` on real scanned pages. 4 of its styles are not openly licensed: Latha
  (proprietary) and three uniAmma fonts (unknown origin).
