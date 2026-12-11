# v1.13 December Evidence Update — Verification and Review Record

**Date:** 2026-12-10
**Scope:** The v1.13 release: `synthesis/`, `README.md`, `threat-model-data.json`, the scenario suite, `research/sources/Landscape-Update-2026-12.md` and the research notes it corrects.

## 1. Source verification

Candidate leads came from eight bounded searches covering 2026-09-20 to 2026-12-10. Four ran by topic (agentic incidents; supply chain and model layer; frameworks and regulation; research papers and vendor reports). A fifth, gap-finding search across MCP servers, coding agents, hosted providers, model hubs, inference servers and in-the-wild injection added twelve evidence rows (D44–D55) and one standards listing (F10). Because that search was still finding new material, the research continued under a stopping rule fixed before the sixth search's results were read: keep running gap searches until one changes no rating, no risk score and no control requirement; a further instance of a mechanism already in the tables does not count as a change. The sixth search returned 83 leads and added 24 rows (D57–D80) and new control requirements, with no rating change. The seventh returned 50 leads and added 16 rows (D81–D96) and one rating change (Category 6). The eighth returned 46 leads and was first judged to change nothing, so the research stopped. Review showed that one of its items had been set aside inconsistently; adopted (D97), it adds a control requirement, so the stopping rule was not met. No ninth search was run, and the research was ended by decision on falling yield. The rule was fixed after the fifth search, not before the research began; the eighth search could not reach some sources; and leads that were not fetched were judged from search summaries. The source note, section 6, records these limits, and section 5 lists the eighth search's items with the existing row each was judged to repeat. The search output was treated as leads only, because the search tooling returns model-written summaries of pages.

Before any lead was used, its primary page was fetched again as raw bytes, reduced to text (PDFs through `pdftotext`), and the specific figures, dates, identifiers and quoted phrases were matched as strings against that text. 199 pages were checked this way: 83 for the first five searches and one backfill, 37 for the sixth search, 44 for the seventh and 35 for the eighth. Nine further fetches gave no text that matched (a script shell, a block page, an empty body or, for one preprint, a page whose figures did not match the lead) and their leads were not adopted. One more saved response, a Barracuda page from the fifth search, was a gzip-compressed body that this pipeline did not decompress, and the source note first recorded the page as returning no content. Review found the error. The response was decompressed and read on 2026-12-10 and is described in the source note's section 5; it is not among the 199, and no row or rating rests on it. Every other saved response was then checked for a compressed or binary body: apart from the two PDFs, which were read through `pdftotext`, none has one. One page (D45, Apiiro) returns only a script shell to a raw fetch and was read as rendered page text in a browser; a second vendor's page for the same campaign was read raw. Three secondary pages were read only to test whether D12 had an independent second source (none did: all three cite D12's write-up); they are not sources for any row, and one of them was also read as rendered text. Leads whose primary page could not be retrieved, or which were seen only through press or aggregators, are listed under "Not adopted" in the source note and carry no rating.

Five further papers were read on 2026-12-10 as page text in a browser, after review asked for them, and are not among the 199: the abstract pages of arXiv:2606.20717 (MIRAGE), arXiv:2607.00481 and arXiv:2609.27624, and the HTML versions of arXiv:2607.00481, arXiv:2609.27624, arXiv:2602.04653 and arXiv:2604.08407 (D16), each read only for the points the source note cites. Excerpts of the page text as read are saved with the fetched pages (`ax-mirage`, `ax-smt`, `ax-namecollision`, `ax-fogel-body`, `ax-yaim-body`).

Known reading limits, also recorded in the source note:

- arXiv items were read at abstract level. Their numbers are the authors' claims.
- The text of Regulation (EU) 2026/1744 could not be retrieved from EUR-Lex. Adoption and publication dates come from the Parliament's procedure file; entry into force and application dates come from the Commission's AI Act page.
- The CoSAI MCP Security v2.0 paper and the OWASP *Securing Agentic Applications* V2 guide were at first only listed. After review the CoSAI paper was read at source (sections 3.2 and 3.3 of the markdown file in the group's repository; the rest was not read), and the OWASP guide was read in full as text extracted from its PDF, which the owner approved downloading. The requirements quoted in the source note were string-matched against those texts; the comparison with the playbook was by keyword search.
- The OWASP 2026 list was read from the PDF's table of contents and "What's New" section, not entry by entry. The 2025 entry pages for LLM09 and LLM10 were read as page text in a browser on 2026-12-10, after review found the concept note naming them wrongly; the page text was not saved.

Corrections the raw re-read forced on the search leads: Category 8 was already rated 4/5 (a lead assumed 3/5); one lead's "half an hour" key-abuse timing did not match the page and was replaced with the page's own figures; a download count and a "limited public window" claim were replaced with the page's wording; a lead's statement that a later test "did not replicate the Beijing upload" was narrowed to what the page says.

## 2. Release checks

Run from the repository root on 2026-12-10 after the last edit:

| Check | Result |
|---|---|
| `python scripts/citation_drift_detector.py` | 388 citations OK, 0 drifted |
| `python scripts/test_scenario_suite.py` | PASS |
| `python scripts/test_corpus_coherence.py` | PASS (15 checks) |
| `python scripts/build-html.py --check` | PASS |
| `git diff --check HEAD` | no errors |

`build-html.py --check` was already failing at the previous commit (the October component update had not regenerated the HTML); it passes after regeneration.

**Citation remapping.** The suite holds 388 citations. 26 belong to the two scenarios added in this release (SCN-40-AGENT-CONFIG, SCN-41-MODEL-TEMPLATE) and were written against the final text. Of the 362 carried over from the previous release, 135 point at passages that moved or were edited in this release. `citation_drift_detector.py --batch-requote` re-quotes whatever sits at the old line numbers, which pointed 41 citations at unrelated passages (the suite check caught one: SCN-24's score citation landed on a table header). Those changes were discarded. `scripts/citation_remap.py` now maps each cited range through a line diff against the previous commit and re-quotes the same passage. It stops with an error if any line of a cited range was deleted, or if cited lines were rewritten into fewer lines (where it cannot tell an edit from a deletion), so such a passage has to be re-cited by hand. Lines edited in place are re-quoted without an error and have to be re-read.

**Negative controls** (each change was made, the check observed failing, and the change reverted):

| Injected defect | Check that failed |
|---|---|
| Risk-matrix relay row reverted to `1/5 | 1 | 4 | 4` | `test_corpus_coherence.py`: "relay worksheet [8, 12] != matrix [4, 12]" |
| Worksheet relay lookup changed to base 4 | `test_corpus_coherence.py`: "relay worksheet [4, 12] != matrix [8, 12]" |
| Worksheet Section 4 relay evidence rating changed to `1/5 (provisional)` | `test_corpus_coherence.py`: "relay worksheet evidence rating != matrix 4/5". This control passed unnoticed on its first run; the check was then extended (below) and the control repeated |
| README Category 11 rating reverted to 3/5 | `test_corpus_coherence.py`: "README threat evidence ratings disagree with structured source" |
| Taxonomy Category 11 rating reverted to 3/5 | `test_corpus_coherence.py`: "briefing rating disagrees with taxonomy" |
| Taxonomy T09-MEMORY rating raised to 4/5 (Category 9 is 3/5) | `test_corpus_coherence.py`: "sub-type rated 4/5 exceeds its home Category 9 (3/5)" |
| Structured-data T11-RELAY sub-type rating raised to 5/5 (Category 11 is 4/5) | `test_corpus_coherence.py`: "sub-type rated 5/5 exceeds its home Category 11 (4/5)" |
| SCN-40-AGENT-CONFIG recorded residual changed from 24 to 23 | `test_scenario_suite.py`: "recorded residual 23 != computed 24" |
| One citation's line range shifted by one line | `test_scenario_suite.py` |
| `citation_remap.py` given a cited range whose first, last or an interior line no longer exists | `ValueError`: "cited line 2 was deleted; re-cite this passage by hand" (three cases) |
| `citation_remap.py` given two cited lines rewritten into one | `ValueError`: "cited lines 2-3 were rewritten into fewer lines; re-cite this passage by hand" |

Assertions in `test_corpus_coherence.py` that hard-coded the old relay values (`1/5`, base 4, "provisional") and release strings were updated to the new values. None was removed; the relay check additionally asserts that the stale "provisional" labels are absent from four synthesis files, and that the relay evidence rating in the risk matrix matches the worksheet, the playbook's RELAY-DEF-1 section and the taxonomy. One check was added (fifteen in all): no sub-type rating in the taxonomy or the structured data may exceed the rating of the category in its ID. The check does not show that a category has evidence at its own rating; that judgment is recorded in the source note, section 4.

**Results document.** The line references printed on the "Evidence:" lines of `evaluation/scenario-suite-results.md` were already out of step with the suite at the previous commit (32 of 41 lines). `citation_remap.py` now rewrites them from the suite; after the run, 43 of 43 agree.

**New scenarios.** The two added scenarios stipulate their control states, like the other 39. They exercise the new BASE_RISK rows and the per-path SC-DEF-2 rating; they are not tests of any deployment.

**Re-score against the December rows.** `python scripts/rescore_december_rows.py` recomputes every stored residual (43 risk records, no arithmetic mismatch) and then re-scores the suite as a stress case, with every YES on a control that a December worksheet row names set to PARTIAL. Six residuals and four tiers move (five and three among the 41 records of the 39 carried-over scenarios), all through AGENCY-DEF-1. No stored record has every primary control at YES, so the suite does not exercise the 0.3 to 0.7 step; the release manifest states that limit.

**What these checks do not show.** They establish internal consistency, citation integrity and arithmetic. They do not establish that a rating is right, that a source is right, or that any control works in a deployment. `citation_remap.py` re-quotes a cited passage after it was edited, so the quote-match check cannot show whether an edited passage still supports the scenario that cites it. Of the 135 remapped citations, 75 moved without any change to the quoted text. The other 60 cite ten passages whose text changed. In seven of the ten the only change is an edition label (`:2025`) added to an OWASP ID. The other three are the worksheet's residual-rule block (cited by all 39 carried-over scenarios; two lookup rows added, the relay value updated, a note on pending tests added under Step 4), the RELAY-DEF-1 section cited by SCN-23 (evidence status updated) and the ISC-DEF-1 section cited by SCN-02 (its evidence rating line now reads 3/5; the control text is unchanged). All ten were re-read and still support the scenarios that cite them. No deployment test named in the playbook's December extensions was executed.

## 3. Review rounds

**Method.** Each round ran three fresh reviewer subagents, started together and blind to each other and to every earlier round: Rex (structure), Vera (premise) and Gosset (statistics and methods). All three received the same brief: the path to the whole release, one line on what it is and the decision it supports, the material they could check, and what was out of scope. The brief carried no earlier verdicts, no hints and no statement of confidence; only its factual lines (file counts, saved-page names) were updated between rounds. The author session checked every finding at the quoted location before accepting it, made all fixes itself, and re-ran the release checks in section 2 after each fix pass. No file was edited while reviewers were reading.

**Counts (findings graded P0 to P2, all three reviewers together).**

| Round | P0 | P1 | P2 |
|---|---|---|---|
| 1 | 0 | 3 | 6 |
| 2 | 0 | 2 | 7 |
| 3 | 0 | 2 | 7 |
| 4 | 0 | 3 | 2 |
| 5 | 0 | 1 | 2 |
| 6 | 0 | 3 | 5 |
| 7 | 0 | 2 | 3 |
| 8 | 0 | 2 | 6 |
| 9 | 0 | 0 | about 6 |
| 10 | 0 | 1 | about 3 |
| 11 | 0 | 1 | 3 |
| 12 | 0 | 2 | 4 |
| 13 | 0 | 2 | 4 |
| 14 | 0 | 0 | 2 |
| 15 | 0 | 0 | 3 |
| 16 | 0 | 0 | 5 |
| 17 | 0 | 0 | 2 |
| 18 | 0 | 1 | 1 |
| 19 | 0 | 0 | 3 |
| 20 | 0 | 0 | 1 |
| 21 | 0 | 0 | 6 |

No round produced a P0. Per-finding detail for rounds 1 to 14 was not carried into this record; every accepted finding from those rounds was fixed before the next round started.

**Stop condition.** The owner asked for rounds until one returned no P0, P1 or P2 finding. That condition was not met. The owner ended the loop after round 21 (2026-12-10). The round-21 fixes below were applied and passed the release checks, and no reviewer has read them. From round 15 on, each round's findings were new and small, and the count did not fall toward zero.

**Rounds 15 to 21, by reviewer.** "PASS WITH NOTES" is the reviewer's own verdict.

- **Round 15.** Vera, PASS WITH NOTES: P2, no record of any pilot (statement added to the manifest and README); P2, the likelihood note compared ratings with the scale in one direction only (fixed). Rex, PASS WITH NOTES: no findings. Gosset, PASS WITH NOTES: P2, a vendor page logged as returning no content had been saved compressed (decoded, read, source note corrected; a scan of all saved files found no other compressed body).
- **Round 16.** Vera, PASS WITH NOTES: P3 on the pilot. Rex, PASS WITH NOTES: P2, playbook Model Extraction row out of step; P2, "rows not listed agree" was untrue for the LoRA row; P3, a stale count in `AGENTS.md`. Gosset, PASS WITH NOTES: P2, relay row against the claim that its clause binds; P2, the 3/5 bar had only been applied upward; P2, Appendix F's conditions not set against Category 7. All accepted and fixed: the likelihood audit became a full-row table, and the bar was applied to the ratings already at 3/5.
- **Round 17.** Vera, PASS WITH NOTES: P3, a circular sentence about the pilot. Rex, PASS WITH NOTES: P2, Model Extraction text in the structured data. Gosset, PASS WITH NOTES: P2, the Model Extraction elevated case went beyond the evidence; P3, "grounded in evidence" in the README. All accepted and fixed. Gosset noted that D16 had been read only as an abstract; its HTML version was then read and the statements that depended on it were updated.
- **Round 18.** Vera, FAIL: P1, the worksheet's score lookup let a malicious third-party skill or MCP server that executes code score no higher than MEDIUM (fixed: that path now takes the supply-chain chain's score). Rex, PASS WITH NOTES: P2, the likelihood audit left out the template-injection path (added). Gosset, PASS WITH NOTES: two P3, both fixed.
- **Round 19.** Vera, PASS WITH NOTES: two P3. Rex, PASS WITH NOTES: P2, the scale-wording choice also decides the five raises to 3/5 (now stated wherever the choice is described); P2, an elevation condition and the same missing control's NO rating both raise one score (Rex could not verify whether this was intended; it predates this release on the Chain B row and is now stated as a rule with its alternative); one P3. Gosset, PASS WITH NOTES: P2, one provider's isolation failure (D51) had not been set against the cross-tenant row (added to the audit); one P3.
- **Round 20.** Vera, PASS WITH NOTES: no P0 to P2; one P3, rejected (below). Rex, PASS WITH NOTES: no findings; the item it listed as not verified (the release checks) is covered by section 2. Gosset, PASS WITH NOTES: P2, the condition for raising Category 4 was not set against D58 and D59 (fixed, with the owner alternative stated); P3, wording of the no-attacker rule.
- **Round 21.** Vera, PASS WITH NOTES: P2, the decision the release supports, that the model is published and relied on, cannot be reached without a pilot (not fixable by editing; open, see below); P2, the research method counts every new control requirement as progress and nothing weighs worksheet rows against the session target (now stated in the manifest and the source note; not solved). Rex, PASS WITH NOTES: P2, the OWASP concept note named two 2025 entries wrongly (pre-existing text; corrected against OWASP's entry pages); P2, the worksheet and the risk matrix gave different rules for when Model Extraction takes its elevated row (now one rule). Gosset, PASS WITH NOTES: P2, the worksheet's confidence label for Prompt Injection and Excessive Agency went from MEDIUM to HIGH without the September sources being re-read (label now says so; framework changelog corrected); P2, goal-directed boundary circumvention was held at 2/5 by a no-attacker rule that contradicts the sub-type's own definition (the hold now rests on source count, and a second independent report raises it); P3, two quick-reference lines lacked the limits stated elsewhere (added).

**Findings rejected.** Round 2 and round 20, Vera, P3: the quick-reference header reads v1.12 in a v1.13 release. Rejected both times: component files carry their own versions, the quick reference moved from 1.11 to 1.12 in this release, and the release manifest lists it at that version.

**Disagreements between reviewers, as written.** The reviewers were not asked to reconcile.

- Round 1: Rex and Gosset differed on the rating of model-artifact template injection. The detail was not carried into this record; the rating and its alternative are in the source note, section 4.
- Round 18: Vera graded the skill row of the score lookup P1. Gosset, reading the same row in the same round, called it a stated choice and not a defect. The row was changed.
- Round 12 and round 21, both Gosset: the round-12 reviewer found that goal-directed boundary circumvention should not have been raised to 3/5; the round-21 reviewer found that the rule then used to hold it at 2/5 contradicted the taxonomy. It stays 2/5, now on source count.

**Open after the last round.**

- No timed pilot has been run, and the repository holds no record of a real-deployment assessment under any version. Vera raised this in most rounds at P2 or P3. Editing cannot close it.
- The round-21 fixes have not been reviewed.
- A readability pass followed the last round: wording was shortened in eight files (`README.md` and seven `synthesis/` files, about 2,700 words removed). An automated comparison with the pre-edit text found every rating, score, count and identifier still present in each file, and the release checks in section 2 passed afterwards. No reviewer has read the shortened text, and the cited passages it reworded were not re-read against their scenarios.
- The rule decisions an owner may reverse are listed with their alternatives in the source note, section 4, and in the release manifest's caveats.
