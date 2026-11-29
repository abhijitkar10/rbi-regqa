# Changelog

## 2026-11-29

- `scripts/audit_ui.py`: local one-question-per-screen audit page with Y/N keys that save straight into the audit CSVs.

- GitHub repo topics added for discoverability.

## 2026-11-25

- Layout check of the PDF (no overfull boxes or undefined references); reproduce.sh now flags Overfull warnings.

- README: numbers checked against the paper (all match); status line updated, link to the draft PDF, Cite section.

## 2026-11-24

- reproduce.sh now runs from a clean clone: the snapshot date was read from raw-HTML file times (not in git, and wrong after a re-fetch); it is now the fixed 21 November 2026. Clean-clone outputs match byte for byte.

- CITATION.cff: version, license, abstract and a preferred-citation for the paper, so the Zenodo DOI record is filled correctly when GitHub is linked. Validated with cffconvert.

- Hand-audit wiring: `analysis/audit.py` turns the filled audit sheets into paper macros (verdicts only are committed). The two audit TODO sentences now fill themselves on `./reproduce.sh`. `arxiv_pack.sh` TODO check now covers numbers.tex.

- Private outreach notes (outside the repo) updated with the three-judge result; nothing in the repo changed besides STATUS.

- arXiv metadata: `scripts/arxiv_meta.py` writes paper/arxiv_meta.txt (title, plain-text abstract from the paper's macros, categories, comments line) and fails on LaTeX left in the abstract or more than 1,920 characters. Runs in reproduce.sh.

- Third judge closed at 209/210: Mistral Large 4 vs Step-5 κ 0.65, vs gpt-oss-120b 0.48. reproduce.sh and arXiv package rerun.
- `scripts/check_refs.py` fixed: it skipped multi-line bib entries without saying so; now all 18 references are checked and pass.

- Three-judge agreement (`analysis/judge_agreement.py`, results/judge_agreement.json): Mistral Large 4 vs Step-5 κ 0.64, vs gpt-oss-120b 0.49; Step-5 agrees with both others better than they agree with each other. One sentence in the judge paragraph, macros in make_numbers.

- Third judge interim: Mistral Large 4 vs Step-5 κ 0.58 (n=108). Fixed `src/judge.py --limit` so resumed runs keep the same seed-0 sample (it redrew on every restart); third-judge job restarted with the fix.

- Claims-vs-numbers pass on the post-grading sections. Abstract, Conclusion and README now scope the name-prefix WrongLender@1 range (1.3–6.3%) to dense, hybrid and re-ranked retrievers; prefixed BM25 stays at 8.2%. Third-judge sample at 91/210.
- Private outreach notes (vault, not in this repo) filled with final numbers; remaining placeholders are the arXiv link, the audit count and weekly hours.
- Grading finished 04:30: every reader fully graded by Step-5. recite.py fixed 2 late gpt-oss-20b cite_gold rows; reproduce.sh rerun. Changes from the partial numbers: gpt-oss-20b acc 0.85 → 0.84, Qwen 0.85 → 0.86; cite range 0.84–0.89; false-refusal range 0.04–0.07; gold-in-context 0.93 (was 0.92); own-family Nemotron +0.039 [−0.005, +0.087], MiniMax −0.016 [−0.062, +0.028] (still no significant preference). No daggers left in Table 5. README gains the reader headline. Mistral Large third-judge sample resumed in the background.
- README: added results so far (retrieval numbers, final), a reproduce section (reproduce.sh, arxiv_pack.sh) and analysis/, results/, paper/ to the layout table. Grading snapshot 02:00: gpt-oss-20b v0 answers 311/318, judged 308.
- arXiv packaging: `scripts/arxiv_pack.sh` builds paper/arxiv.tar.gz (main.tex, numbers, tables, figure, acl.sty and the generated main.bbl, 18 references) and checks it compiles from the tarball alone; warns while \todo markers remain (2: the two audits). Tarball is gitignored. Grading snapshot 00:00: gpt-oss-20b v0 answers 300/318, judged 300.

## 2026-11-23
- Related work: new paragraph on near-duplicate documents citing HiREC (Choe et al. 2025, arXiv:2505.20368, SEC near-duplicates) and Yousuf et al. 2026 (arXiv:2601.11863, metadata prefix beats plain text on regulatory filings); our name prefix is framed as an instance of that practice. Also close, not cited: VersionRAG (2510.08109), version/scope-aware normative QA (2609.18769), Indian govt regulatory RAG factorial study (2609.31660). Grading snapshot 22:00: gpt-oss-20b v0 answers 288/318, judged 285.
- Abstract: headline results replace the \todo, all macros (WrongLender@1 14.2% → 1.3–6.3% with name prefix, R@5 0.84 → 0.95, reader accuracy 0.92 vs 0.34 by gold-in-context, expert R@1 0.37 → 0.77 with deployment lender). Recheck after grading. Grading snapshot 20:00: gpt-oss-20b v0 answers 276/318, judged 273.
- Conclusion (Section 6): three findings (wrong-lender confusion and the name prefix; retrieval sets the reader ceiling; real questions rarely name the lender) and one recommendation (put document identity in every chunk, decide the entity before retrieval). Body ends on page 6; 8 pages with appendices. Grading snapshot 18:00: gpt-oss-20b v0 answers 265/318, judged 262.
- Limitations, reader side: one judge (κ \JudgeKappa{} to a second), lenient refusal counts empty replies, most readers saw the weaker retriever's context, one run at default sampling. Paper 8 pages, page 8 is the failure appendix. Grading snapshot 16:00: gpt-oss-20b v0 answers 252/318, judged 247; everything else done.
- Results: reader paragraphs written (macros \RdAccRange, \QwenUnStrict, \BoltAccBest, \FailHedgeQwen, …) replacing the reader TODO; paper 7 pages, no overfull boxes. Grading snapshot 14:00: qwen v0 317/318, gpt-oss-20b 235/318, unans gpt-oss 72/73.
- Fixed citation parsing: readers' [S1, S3], [S1(2)], [S1–S3] and 【S1】 citations were dropped. New `parse_cites` in src/answer.py; `scripts/recite.py` recomputes cited / cite_gold in stored files (330 rows; added to reproduce.sh). Table 5 cite column: Ministral 0.68–0.69 → 0.86–0.87, gpt-oss-20b 0.76 → 0.87. Added Appendix B, failure counts per reader (`analysis/failures.py`). Grading snapshot 12:00: qwen v0 308/318, gpt-oss-20b 220/318, unans qwen 73 (done), gpt-oss 72.
- Reader breakdown: `analysis/reader_breakdown.py` (by type, by set, by gold-in-context), macros and reproduce step. Partial: 0.92 with gold in context vs 0.34 without; applicability 0.75 vs obligation 0.86. Grading snapshot 10:00: qwen v0 299/318, gpt-oss-20b 206/318, unans qwen 69, gpt-oss 70.
- Own-family check: `analysis/self_pref.py` (difference-in-differences + bootstrap CI), wired into make_numbers and reproduce. Partial grades: Nemotron +0.046 [−0.004, +0.099], MiniMax −0.023 [−0.075, +0.027]. Grading snapshot 08:00: qwen v0 292/318, gpt-oss-20b 203/318, unans qwen 64, gpt-oss 62.
- Post-grading dry run: new `analysis/reader_table.py` (Table 5) and reader macros; `summarize_answers.py` writes v0best results to its own file; reproduce.sh runs both. Corrected the Answering paragraph: the main reader runs used name-prefixed hybrid BM25+BGE-base with BGE-reranker-base (gold in top 5 for 85%), not the best configuration (95%, two-reader ablation). Paper now 7 pages.
- Grading at 06:27: ministral-8b and -14b done; qwen 284, gpt-oss-20b 195 (answers 287 / 197); unans_v1 qwen 58, gpt-oss 57.
- Prose pass (no-ai-slop) on Introduction, Related Work, Benchmark and Experiments: six small edits for active voice and plain definitions; numbers and citations unchanged; still 6 pages.
- Grading at 04:27: v0 bolt, lightning, minimax and both v0best readers done (318); ministral-8b 313, ministral-14b 284, qwen 279, gpt-oss-20b 192; unans_v1 qwen 48, gpt-oss 51, rest done.
- Claims-vs-numbers pass: every number in the finished sections traced to numbers.tex, a generated table, or the code. Corrected "about 240 Directions" and "about a hundred Master Directions" to the RBI press release figures (244 Directions, 9,445 circulars repealed, 11 entity types) and added the citation.
- Grading at 02:27: Step-5 graded v0 bolt 318, lightning 317, minimax 296, ministral-8b 274, qwen 267, ministral-14b 193, gpt-oss-20b 190; v0best 212/246; unans_v1 qwen 44, gpt-oss 37, rest 73/73.
- Retrieval error analysis (`analysis/miss_analysis.py`, Table 4, new Results paragraph): every question the best configuration misses at R@5 is tagged as near-copy (same text, other lender: 6 of 72), right rulebook but another paragraph (13/17 rulebook wording, 39/55 customer; mostly a neighbour within 3 paragraphs), other lender with different text, or another topic (11 customer). 9 misses have boilerplate gold paragraphs (copies in 10+ rulebooks). Limitations: one gold paragraph per question, so retrieval scores are lower bounds. Wired into reproduce.sh and numbers.tex.
- Grading progress (Step-5): bolt v0 done (318/318); lightning 302, minimax 257, qwen 256, ministral-8b 221, v0best lightning 181 / bolt 160, gpt-oss-20b 179, ministral-14b 142.

## 2026-11-22
- Grading progress snapshot (Step-5): bolt 307/318, lightning 263, qwen 253, minimax 228, ministral-8b 196, gpt-oss-20b 162, v0best lightning 152 / bolt 137, ministral-14b 104.
- Backlog: outreach item done (kept outside the repo).
- Backlog: three new items that don't wait on grading (retrieval error analysis, claims-vs-numbers pass, prose pass).
- Contact email under the author name: Abhijit's Gmail (his choice).
- Grading stall fixed: the Mistral Large second judge had every answer file on its command line, so the finisher's process check thought MiniMax, gpt-oss-20b and Qwen were being graded and never restarted them (no progress since ~18:50). The check now matches the judge model and answer file exactly; Mistral Large is paused until Step-5 grading is done (it also competes for the NVIDIA quota, which is returning rate-limit errors). All 9 reader judges running again.
- arXiv package (scripts/arxiv_package.sh) builds and compiles from a clean folder; scripts/check_refs.py verifies every reference and scans for chatbot leftovers and TODOs (arXiv's May 2026 one-year-ban rule for unchecked AI output). 5 TODOs remain, all waiting on grading, the audit or the contact email.
- `reproduce.sh`: one command from results to PDF (`./reproduce.sh`), or from the RBI website to PDF (`./reproduce.sh full`: fetch, parse, snapshot check, chunk, embed, rank). Verified: the paper stage regenerates every number unchanged. LLM stages are not rerun (outputs committed).
- Check-in 18:50: Step-5 grading 60-80 % per reader; gpt-oss-120b second-judge sample complete (210), Mistral Large 4 slow (19).
- **RBI text no longer in the repo** (Abhijit's call, since the RBI website reserves its rights): data/html/ and the audit CSVs are untracked and gitignored; local copies kept. `./scripts_fetch_html.sh` + `src/parse.py` rebuild the corpus, and `scripts/snapshot_hashes.py --check` compares it with fingerprints of every paragraph in our 21 Nov snapshot (data/catalog/paragraph_hashes.tsv), listing any amended paragraph and the questions that use it. A fresh fetch of two Directions (84 and 57 paragraphs) matched exactly. Questions keep their short evidence quotes. Added LICENSE (MIT, code); annotations CC BY 4.0. The text remains in earlier commits.
- Second judges: Gemma-4-31B and GLM-5.3 time out on NVIDIA; gpt-oss-120b (Groq) and Mistral Large 4 (NVIDIA) both work, so both grade a seeded sample of 30 answers per reader for agreement with Step-5 (each shares a family with one reader; agreement is reported with and without it). First 34 overlaps: gpt-oss-120b matches Step-5 on 88 %.
- CITATION.cff added. RBI's website says "All Rights Reserved" and restricts caching and framing; whether to keep the Directions' full text in the public repo is an open decision.
- Figure 1 (analysis/fig_wronglender.py): wrong-lender rate at rank 1 by chunking and retriever, on page 1. matplotlib added to requirements.
- Breakdown of the best retriever (analysis/breakdown.py): applicability questions are hardest (R@1 0.56, R@5 0.83, n=41) vs obligations (0.78 / 0.95); MiniMax-drafted questions are harder to retrieve than Nemotron's (R@5 0.91 vs 0.98).
- src/judge.py --limit now draws a seeded random sample of answers that need the LLM judge (for the second-judge agreement check).
- Audit sheets for the hand checks (scripts/make_audit.py, seed 42): audit/questions_100.csv, audit/unanswerable_30.csv (with the five passages a reader saw), audit/expert_unanchored.csv (with five BM25 candidate paragraphs each).
- Paired bootstrap 95 % CIs (analysis/bootstrap.py, 10,000 resamples): name prefix vs best without, R@5 +0.07 to +0.15 and wrong-lender -8 to -16 points; customer vs rulebook wording, R@5 drop 0.11 to 0.20; re-ranker gain larger on customer wording by 0.11 (0.05 to 0.17). All exclude zero.
- **Lender-aware re-ordering** (analysis/lender_aware.py): a keyword match finds the lender type in 301 of 318 questions (99.7 % correct). Moving that lender's rulebooks to the front of the top 30 cuts wrong-lender results on plain 800-char windows from 14.2 % to 1.6 % (R@1 0.63 -> 0.74) but R@5 stays at 0.88, below the name prefix (0.95); on prefixed chunks it adds little. Expert questions mostly name no lender; defaulting to the deployment's lender (commercial banks) lifts R@1 0.37 -> 0.77 (ceiling 0.80), which shows the value of deployment context, not a fairer retriever. Paper Table 3.
- STATUS.md now holds a ranked backlog; a check-in every 2 hours works through it.
- **Expert subset retrieval (35 hand-written questions, analysis/expert_any.py):** 29 of 35 never say which kind of lender they mean. Strict (gold = Commercial Banks rulebook): name-prefixed paragraphs + BGE-reranker-v2-m3 reach R@1 0.37, R@5 0.71, and the top result is another lender's copy for 54 %. Counting a near-identical copy (Jaccard >= 0.9) in any lender's KYC rulebook as a hit: R@1 0.51, R@5 0.77. The retriever finds the rule but cannot know whose rule the user needs.
- Fixed "an commercial bank" left by the expert re-anchoring (src/anchor_expert.py and data/benchmark/expert.jsonl); retrieval numbers unchanged after the rerun.
- **Customer wording, paired on the same 273 questions** (analysis/customer_gap.py): the best retriever falls from R@5 0.96 to 0.80, BM25 on the same chunks from 0.78 to 0.42. The cross-encoder adds 0.07 R@5 over its hybrid input on rulebook wording but 0.18 on customer wording. The misses are not near-copy confusions (wrong-lender 1.5 %); the top result comes from a rulebook on another topic (right rulebook at rank 1: 80 % vs 91 %).
- Paper: near-copy table, corpus dates (59 of 96 Directions amended, 5 Dec 2025 to 19 Oct 2026; snapshot 21 Nov 2026) and the prompts appendix, all generated from files (analysis/paper_extras.py, make_numbers.py).
- Expert subset: 35 of 44 answerable questions now tied to a verified paragraph.
- Drafting finished: both generators covered all 322 paragraphs (errors retried once). Quote check pass: Nemotron 619/627, MiniMax 599/605; 20 Nemotron questions dropped for "this paragraph"-style references.
- **Benchmark v1:** 318 answerable questions (167 Nemotron, 151 MiniMax; 26 Directions) + 73 unanswerable. Unanswerable candidates were checked by two verifiers (Step-5 and gpt-oss-120b) over the top-5 retrieved passages; they agreed on 81/90 and 73 were kept (both said not answered).
- Plain-language paraphrases (Nemotron-3.5-Super): 273/318 kept the lender type and form v1_customer; they are plainer but still close to the rulebook's wording.
- **Retrieval, officer wording (318 questions):** best = paragraph chunks prefixed with the rulebook name + hybrid (BM25 + Qwen3-Embedding-0.6B) + BGE-reranker-v2-m3: R@1 0.77, R@5 0.95, right rulebook at rank 1 91 %, wrong lender's near-copy at rank 1 2.2 %. Without the name prefix the best is R@5 0.84 (fixed windows) with 14.2 % wrong-lender; plain paragraphs do slightly worse than overlapping windows (R@5 0.79). The name prefix is the single biggest win.
- Readers answer from a fixed earlier retriever (paragraph + name, hybrid BGE-base + BGE-reranker-base: R@5 0.85, wrong-lender 3.5 %). Ablation: the two Nemotron readers also answer from the best retriever's passages.
- Robustness: answer/judge/verify scripts skip failed calls so reruns retry them; scripts/finisher.sh restarts answering and judging every 30 min until done (free-tier daily caps). Groq gpt-oss-20b hit its daily cap after 141 answers.
- Refusals scored strictly (exact NOT FOUND) and leniently (any clear "not in the passages"); empty answers counted.

## 2026-11-21

- Repo created. Paper plan in PLAN.md (decided in two planning rounds with Abhijit).
- Catalogued all 379 RBI Master Directions from rbi.org.in. RBI consolidated its rules in November 2025 into entity-wise Directions; the kyc-rag rulebook (KYC Master Direction, Aug 2025) is superseded for commercial banks by the Commercial Banks KYC Directions 2025 (updated 2026-10-01).
- The PDF host (rbidocs.rbi.org.in) returns a JavaScript bot check to scripts, so the text comes from each Direction's HTML page instead (fetched with Firecrawl). This keeps paragraph numbers, so citations are paragraph-level rather than page-level.
- Parsed 98 Directions into 8,161 numbered paragraphs (handles "1.These", a number alone on a line, and deleted-paragraph gaps). Three technical Directions still parse coarsely (capital charge, NBFC ALM, NBFC financial statements); they stay as distractors and are not question sources.
- Chunk sets: fixed 800/200 windows (10,885), one per paragraph (10,254), and per paragraph with the rulebook name prefixed. Embedded with BGE-small and BGE-base; Qwen3-Embedding-0.6B and BGE-M3 added for the best chunk set.
- Question drafting, paired on the same 322 paragraphs (299 from 19 source rulebooks, 23 where another lender's KYC rule differs from the commercial-bank text). Only 23 paragraphs qualify because the nine lender-specific KYC rulebooks are near word-for-word copies.
- Generator changes, all measured not guessed: Gemini 3.5 Flash then Gemini 2.5 Flash ran out of free daily quota after about 25 paragraphs each (their drafts kept in data/questions/extra/); SambaNova out of credit; Mistral Medium rate-limited; Kimi K3.1 Pro 100-200 s per paragraph. Final pair: **Nemotron-3-Ultra** and **MiniMax-M3.1-Flash**, both 100 % exact-quote rate in the pilot.
- Early retrieval check on 52 questions: hybrid R@5 0.94; the BGE re-ranker raised R@1 but also picked the wrong lender's near-copy more often (10 % vs 4 %).
- Expert subset: kyc-rag's 50 hand-written questions re-anchored to the 2025 Commercial Banks KYC Directions ("Regulated Entity" -> "commercial bank"); quote verified by script, to be audited by hand.
- Quote check made tolerant of what models do when copying (ellipses, dropped list markers like "(iv)", different hyphen characters); every part of the quote must still appear in order. Recomputed for all drafts: Nemotron 99.6 %, MiniMax 99.1 %.
- Near-copy measurement (analysis/near_copies.py): 76-87 % of KYC paragraphs for the six other bank types are near-identical (word-trigram Jaccard >= 0.9) to the commercial-bank KYC Directions; NBFC, AIFI and ARC versions are mostly edited (68-77 % in 0.5-0.9).
- Closest prior work confirmed: RIRAG / ObliQA (Gokhan, Wang, Gurevych, Briscoe 2024; Abu Dhabi regulations). Bibliography entries checked against the arXiv API (paper/related.md).
- Paper draft started (paper/main.tex, ACL preprint style); every number comes from paper/numbers.tex, generated by analysis/make_numbers.py.
- Gemini free tier now allows only about 20 requests per model per day (3.5 Flash, 2.5 Flash, 3.1 Flash-Lite all hit it); Groq gpt-oss-120b hit its 200K tokens/day. Customer-wording rewrite moves to a non-Gemini model.
- Outreach material (professor list, email drafts, interview pack) kept out of this public repo.
- Free LLM endpoints tested with a one-line prompt: Gemini 2.5/3.5 Flash, Groq gpt-oss-20b and Qwen3.8-27B, Ministral-8B, Nemotron Bolt work; Mistral Medium and GLM-5.3 were rate-limited; Cerebras needs payment. The FreeLLMAPI gateway is down because the Dell is offline.
