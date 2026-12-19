# Report structure: past top reports, and our outline

Planning file only, not report prose. Every number below is copied from the file named next to it. The Agent Log
appendix is planned separately and is not covered here. Written 2026-12-14.

## 1. What past reports look like

Four past top reports were read from the course Drive folder (text extracted from the PDFs; page counts come from page
markers where the extraction has them, otherwise they are estimates).

| id | Title | Format (from text cues) | Length / sections | Notable conventions |
|---|---|---|---|---|
| 11 | Enhancing Spatial Reasoning in VLMs via Chain-of-Thought Prompting and Reinforcement Learning | IEEE conference, two-column ("Abstract—", roman-numeral sections, "TABLE I", "Fig. 1:") | about 9 pp incl. refs; I Intro, II Background and Related Work (A–C), III Methodology (A–G), IV Results (A–E incl. "D. Ablation Studies"), V Conclusion + "A. Future Work", References | 35 refs. Abstract of 7 sentences. Contributions given as prose in the intro, not bullets. No early figure (Fig. 1 sits in Results). 7 tables. Negative findings stated up front ("naive CoT ... can even harm"). No team-contributions section found in the extracted text. |
| 1 | Binary Quantization for Video Representation Learning | IEEE conference, two-column ("Index Terms—", I–IV) | about 5 pp (estimate); I Intro, II Literature Review, III Methodology and Results (A–F), IV Conclusion, Contributions, References | 4 refs. Fig. 1 in the intro (reproduced method figure). Method and results merged. Negative segmentation result reported openly with reasons. "CONTRIBUTIONS" section (one paragraph per member) just before References. Repo link in abstract. |
| 6 | Discrete Diffusion for Abstraction and Reasoning | ACL-style two-column (numbered "1 Introduction", "2.2.1", "Table 1:", "Figure 1:") | 10 pp incl. refs and an empty appendix stub; 12 sections: Intro, Literature Review, Dataset, Augmentation, Why X?, Approaches, 3 implementation sections, Experiments and Results, Limitations, Individual Contributions | 17 refs. Numbered contribution list in the intro ("Specifically, the contributions are as follows: 1. 2. 3."). Results as "Key Findings" bullets, success and failure example figures (qualitative), a "Limitations" numbered list. Unfinished part admitted ("could not be completed"). "Individual Contributions" bullets per member, then Acknowledgements (incl. AI use). |
| 12 | CogniLLM | ICLR template, single-column ("ICLR Template" header) | 9 pp incl. refs; 1 Intro, 2 Related Work, 3 Methodology (with its own sub-results), 4 Experimental Setup (Dataset, Baselines), 5 Results, 6 Discussion, 7 Failure Analysis, 8 Future Work, 9 Contribution and Code | 7 refs. Abstract of 5 sentences with the headline number against baselines. Component bullets in the intro. Fig. 1 pipeline figure early in the method; one main table that is a cumulative ablation (each row adds a component). Dedicated "Failure Analysis" section. Contributions one line per member + repo link, before References. |

### Common pattern

- **Section order (all four):** Abstract → Introduction → Related work / Literature review → Method → (Experimental setup) →
  Results (with ablations) → Discussion / Failure analysis / Limitations → Conclusion (+ Future work) → Contributions →
  References → (Appendix). Three of four put team contributions as a short section *after* the conclusion and *before*
  the references.
- **Page share (body, from report 11's character positions; the others match roughly):** intro about 6%, related work
  about 12%, method about 28%, results about 36%, conclusion/future work about 13%. In pages of a 9-page body: intro
  about 1, related 0.75 to 1, method 2 to 2.5, results 3 to 3.5, discussion + conclusion 1.
- **Abstract:** 5 to 7 sentences, one paragraph: (1) problem and why it is hard; (2) what we do; (3) how we evaluate;
  (4) the headline result, with a number against a baseline (report 12) or a qualitative finding (11); (5) one
  negative or surprising finding; (6) the takeaway. Two of four end with the repo link.
- **Figures and tables:** a pipeline figure early (reports 1 and 12, in the intro or at the start of the method); one
  main results table; an ablation table or ablation bullets; qualitative success/failure examples (report 6);
  failure analysis as its own section or subsection (reports 6 and 12). IEEE style: "TABLE I" captions above tables,
  "Fig. 1" captions below figures.
- **Contributions in the intro:** a numbered or bulleted list of 3 items (reports 6, 12); report 11 uses prose.
- **Team roles:** unnumbered "Contributions" / "Individual Contributions" section, one paragraph or bullet per
  member, after the conclusion. Report 6 also states AI-tool use in its acknowledgements.
- **References:** 4 to 35 (median about 12); the VLM report (11) has 35, mostly arXiv links.
- **Honesty conventions:** negative or unfinished results are stated plainly with reasons (reports 1, 6, 12).
- **Document class to use: `IEEEtran` in conference mode, two-column** (`\documentclass[conference]{IEEEtran}`).
  Reasons: it is the format of the closest past report (11, VLMs) and of report 1; two-column at 10 pt fits noticeably more
  text into the 9-page cap than our current 11 pt, 1 in single-column `article` (`report/main.tex`); and our content is
  table-heavy, which IEEE's compact tables suit. Cost: the decision-loop TikZ figure and wide tables need
  `figure*`/`table*` or a resize to `\columnwidth`.

## 2. Our outline (REVISED with DS, 2026-12-14; supersedes the first draft)

**Rules.** IEEEtran conference, two-column, about 8 pages body (soft limit; references excluded; Agent Log appendix
written separately). It is a paper: no job ids, commit hashes, file paths, config names or internal labels (v4/v5 may
appear only as "first probe" / "retrained probe"). Runs are described in words ("100 held-out test courses, flown once",
"40 validation courses", "a repeat of the same configuration"). **Numbers only from `report/NUMBERS.md`**; anything
missing is `\todo{number}`. No AI-essay padding: short sentences, no "delve/crucial/landscape", no bullet-list prose
in the body except the contributions list and the limitations list. Every claim either cites a paper from
`report/related_work.md` (arXiv id present) or a number in NUMBERS.md.

| Part | Pages | Writer | Content |
|---|---|---|---|
| Title + abstract + index terms | 0.4 | A | 6 sentences: problem, approach (gate + VLM with probe), setup, headline (held-out test), negative finding (raw VLM answer near-uninformative in flight; detectors fail), takeaway |
| I Introduction | 0.8 | A | problem, why it is a flight problem (asking costs time/distance), approach, 3 numbered contributions, one headline sentence |
| II Related work | 0.6 | A | 3 paragraphs: learned/adaptive triggers (CoDrone, AESOP, AdaDrive, ...); uncertainty/deferral + fast/slow systems; thin obstacles + VLM blind spots + probing hidden states |
| III Method | 2.0 | A | **Fig. 1 architecture diagram (TikZ, figure*)**; A simulator and courses; B fast stack + rule controller (incl. evade: climb, fixed bypass, descend); C cost of asking (hold d = 1 s); D the gate (label, features, MLP, threshold); E the slow system: one question about the drawn path, **Fig. 2 what the VLM sees (`report/figures/vlm_input.png`)**, raw answer vs linear probe on the frozen hidden state; F policies (never/always/gate/oracle) and metrics (crash rate + Wilson CI, outcomes, calls/flight, paired McNemar) |
| IV Results | ~2.5 | B | A saved frames: Table I (depth vs VLM vs depth+VLM; probe vs raw score vs height on depth-missed frames; detectors one line; gate AUROC vs baseline one sentence). B headline on held-out test: Table II + **Fig. 3 crash rate vs calls/flight** (`figures/crash_vs_calls_test.csv`), paired tests. C repeatability on 40 val courses: small Table III (`figures/val_runs.csv`). D why flights still crash: **Fig. 4 stacked bars of crash causes** (`figures/crash_causes_test.csv`) + wire share + probe "no" scores + the bypass/range mismatch. E surrogate-VLM gate-label ablation: 2 to 3 sentences, labelled "surrogate VLM". F placeholder paragraph `\todo{dev-100 results}` for the bypass fix + lower probe cut, saying these 100 courses were the test set before |
| V Discussion + limitations | 0.6 | B | when vs what (oracle gap is timing), what the VLM knows vs says, negative results; numbered limitations (simulation only, one map, fixed delay, 8B not on-board, small counts / run variance, test courses reused as dev afterwards) |
| VI Conclusion | 0.2 | B | 3 to 4 sentences + 2 future-work lines |
| Contributions | 0.2 | B | Track: Agent (one sentence, points to the Agent Log appendix). One `\todo` paragraph per member (each writes own) |

Labels (shared): `fig:arch`, `fig:vlm_input`, `fig:crash_calls`, `fig:causes`, `tab:frames`, `tab:test`, `tab:val`,
`sec:intro`, `sec:related`, `sec:method`, `sec:results`, `sec:discussion`, `sec:conclusion`. Policy names in text:
*never*, *always*, *gate*, *oracle* (italic via `\pol{}`). Macro file: `report/macros.tex` (owned by A).
