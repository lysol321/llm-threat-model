# LLM Threat Modeling Framework — Release Manifest

**Release:** v1.13 December evidence update
**Date:** 2026-12-10
**Status:** Pilot candidate pending team-specific assessment and sign-off

## Purpose

This manifest is the canonical pointer for the coherent v1.13 corpus. Component versions are independent; the table below identifies the exact versions that belong to this release.

## Included synthesis files

| File | Version / state | Role |
|---|---|---|
| `synthesis/framework.md` | v1.13 | Umbrella framework, release history, and operational architecture |
| `synthesis/threat-taxonomy.md` | v1.13 | Master taxonomy with canonical agentic subtype IDs and evidence calibration |
| `synthesis/risk-matrix.md` | v1.13 | Machine-checkable base/elevated scores, Wild_vs_Theory confidence, and regulatory mapping |
| `synthesis/defense-playbook.md` | v1.13 | Defense controls, ownership, limitations, and assurance gaps |
| `synthesis/assessment-template.md` | v1.13 | Engineering worksheet, routing, control ratings, and residual-risk workflow |
| `synthesis/quick-reference.md` | v1.12 | Operator triage and decision gates; OWASP 2025 and 2026 mapping |
| `synthesis/attack-surface-catalog.md` | v1.8 | Classical and agentic trust-boundary surface inventory |
| `synthesis/attack-trees.md` | v1.9 | Three canonical chains plus scoped agentic branches with canonical metadata and node IDs |
| `synthesis/asset-inventory.md` | v1.4 | Protected assets, including durable memory, skills, identity, relay, provenance, agent configuration and keys |
| `synthesis/assumptions.md` | v1.5 | Explicit behavior, deployment, identity, and trust-boundary assumptions |

## Operational and generated artifacts

| Artifact | Release state | Validation |
|---|---|---|
| `evaluation/scenario-suite.json` | 41 documented tabletop scenarios; includes monitor, compaction, cleanup and configuration regressions and two December supply-chain cases | `python scripts/test_scenario_suite.py` |
| `threat-model-data.json` | Structured source v1.13 | `python scripts/test_corpus_coherence.py` |
| `llm-threat-model.html` | Generated from structured source and current Markdown | `python scripts/build-html.py --check` |
| `research/sources/Last-30-Days-Agentic-Threat-Updates-2026-07.md` | Evidence note; June 4 source labeled pre-window corroboration | Citation and corpus checks |
| `review/red-team-2026-07-20-agentic-update.md` | Adversarial review that drove v1.9 | Findings preserved as review history |

## December 10 evidence update (v1.13)

Evidence window 2026-09-20 to 2026-12-10. Each source in the December evidence tables was fetched again and its figures matched against the page text (raw text for all but one page, read as rendered text). Five papers that a rating decision leans on were read separately on the release date, and one earlier provider report was not re-read. Source ledger with per-source reading method, limits and exclusions: `research/sources/Landscape-Update-2026-12.md`. Change table: `framework.md` v1.13 revision notes. Review record: `review/review-panel-2026-12-10.md`.

- T11-RELAY evidence 1/5 → 4/5 and overlay score 4/8 → 8/12; the "provisional" label is removed across the taxonomy, risk matrix, worksheet, attack trees, surface catalog, structured data and SCN-23-RELAY.
- Category 11 evidence 3/5 → 4/5, following its relay sub-type. Category 6 evidence 2/5 → 4/5 on provider-reported distillation campaigns (D81). Category 10 evidence 2/5 → 3/5, with T10-CUA, on results from more than one independent lab. Category 14 evidence 2/5 → 3/5 on an independent re-run of the original study, recorded in the corpus since October (arXiv:2607.00481); no new source. Category 7 evidence 2/5 → 3/5 on researchers' demonstrations against deployed commercial systems (D91, D92). The other nine category ratings are unchanged; Category 4 stays 3/5 (D57 is field-measured paid promotion, with no attacker or loss shown).
- Two new Category 3 sub-types: agent configuration implant (4/5) and model-artifact template injection (3/5). They score through Chain B; no overlay row was added.
- In-wild MCP server, agent-extension, model-hub, inference-provider and key-theft cases recorded (D44–D54) with control extensions; they score on existing rows.
- Sixth-search evidence recorded (D57–D80): field measurements of hidden instructions and of paid content placement in retrieval sources, and advisories for serving stacks, loaders, gateways, coding agents and MCP tooling. They add control extensions and score on existing rows.
- Seventh-search evidence recorded (D81–D96): provider reports of distillation campaigns and of prompt exposure, a second field report of relay tampering, a captured self-forwarding email payload, and lab work on approvals, metered context, system-prompt secrets and guards. They add control extensions and score on existing rows.
- Structured data: the evidence values for controls SKILL-DEF-1 and MEM-DEF-1 now match the threats they address (T03-SKILL 4/5 and T09-MEMORY 3/5, both set in September). The two fields had stayed at 2/5.
- CoSAI *MCP Security* v2.0, read at source (sections 3.2 and 3.3): MA-DEF-1 / MA-DEF-3 gain MCP server and client requirements in the playbook and the worksheet's MCP rows. No evidence rating or base risk score change. The rows can lower a control rating and so raise a residual score (Evidence caveats).
- OWASP *Securing Agentic Applications* V2, read at source (extracted text of the PDF, in full): control extensions under AGENCY-DEF-1, AGENCY-DEF-2, SKILL-DEF-1, MA-DEF-1, MA-DEF-3, PI-DEF-1, PI-DEF-4, CUA-DEF-1, SC-DEF-2 and DET-DEF-1, and one new worksheet row. No evidence rating or base risk score change. The rows can lower a control rating and so raise a residual score (Evidence caveats).
- "December extensions" in the playbook extend SC-DEF-1/2/3, SKILL-DEF-1, RELAY-DEF-1, DOS-DEF-1, MEM-DEF-1, MA-DEF-1/3, PI-DEF-1/3, CUA-DEF-1 and DET-DEF-3, and add DATA-DEF-1, PI-DEF-2, PI-DEF-4 and AGENCY-DEF-2 extensions from the sixth search. No control ID was added or removed.
- The quick reference maps both the 2025 and 2026 OWASP LLM Top 10 editions. The risk matrix records EU AI Act dates after Regulation (EU) 2026/1744 and a US federal procurement order.
- Two scenarios cover the new sub-types (SCN-40-AGENT-CONFIG, SCN-41-MODEL-TEMPLATE); the suite has 41. Like the others they are tabletop records with stipulated control states, not executed tests.
- The deployment tests named in the December extensions are requirements for the assessing team. None is claimed as executed.

## October 26 component update

`defense-playbook.md` and `threat-taxonomy.md` v1.12 add the Qwen3.8 agent-tool egress case (SC-DEF-2 step 5, SC-DEF-4 case, Category 3 sub-type, Category 13 note). Source record: `research/sources/Qwen38-Agent-Egress-2026-10.md`. Release version, scenario suite and other components are unchanged.

## September 19 research integration

`research/sources/Latest-Development-Integration-2026-09-19.md` records adoption of four scoped recommendations and deferred/backfill items. `research/sources/Latest-Development-Evidence-2026-09-19.json` preserves the source/claim ledger. `review/research-integration-2026-09-19.md` records verification and deliberate-defect checks. The research does not establish new field prevalence; required deployment tests are not claimed as executed.

## September 19 corrections

`review/corrections-2026-09-19.md` records the six findings, completed assessment records and negative controls. The new evidence note is `research/sources/Review-Corrections-2026-09-19.md`.

## September 15 corrections

Read `framework.md` v1.10 revision notes and `review/red-team-2026-09-15.md` for the corrected findings and follow-up review. `research/sources/Landscape-Update-2026-09.md` separates new publications from older incidents; `review/verification-2026-09-15.md` records checks and limitations.

## Retained July coverage

- Added canonical subtypes T01-SESSION, T03-SKILL, T05-CAPABILITY, T09-MEMORY, T09-IDENTITY, T10-CUA, T10-REPRESENTATION, and T11-RELAY without creating new top-level categories.
- In July, calibrated agentic overlays to Wild_vs_Theory 1–2 and base/elevated scores 4–10. These are baseline scores; higher reachable-chain or documented deployment scores take precedence. Evidence confidence does not cap risk.
- Integrated MEM-DEF-1, SKILL-DEF-1, MA-DEF-3, CUA-DEF-1, RELAY-DEF-1, DET-DEF-3, and REP-DEF-1 into worksheet routing, PARTIAL definitions, and residual-risk lookup.
- Added structured tabletop scenarios for memory, skill retrieval, skill update/rug pull, agent identity, computer use, session contamination, relay tampering, representation confusion, and capability disclosure.
- Distinguished relay accountability from upstream authorization. Without a direct trusted path or provider-authenticated response, the assurance gap remains unresolved.
- Added durable memory, skill registry, agent identity credentials, relay transcripts, provider trust anchors, and representation provenance to the foundation assets and assumptions.
- Synchronized the structured data source and generated HTML.

## September evidence update

- Category 1/2 confidence is 4/5 for field AI-wrapper key theft; EchoLeak remains 3/5 individually.
- T03-SKILL is 4/5 for malicious distribution, T09-MEMORY 3/5 broadly and InjecMEM 2/5 specifically. Baseline scores are not evidence-based ceilings.
- Existing controls now cover MCP version/authorization/cache/approval boundaries, build/runtime packages, memory ingestion, protected enforcement artifacts and independent logs.

## Evidence caveats

- Response-path relay tampering is Wild_vs_Theory 4/5 on one primary field measurement (unvetted third-party routers injecting code into responses, in about 2% of the routers tested) plus an independent demonstration. Base likelihood is 2, and 3 with an unvetted third-party relay. No incident at a deploying organization is documented. A second field report (compromised proxy services injecting fake tool calls), an agency's summary of a vendor report that arrived on the window's last day, is read as supporting. An owner who accepts it as documented would raise the base likelihood to 3.
- The Wild_vs_Theory scale had two wordings before v1.13. The `quick-reference.md` wording governs. It was chosen after the evidence was read. Under the superseded worksheet Appendix F wording, T11-RELAY and Category 11 could be read as 3/5, and the five ratings raised to 3/5 with no in-wild incident (Category 7, Category 10, T10-CUA, Category 14 and model-artifact template injection) would stay at 2/5. Risk scores do not depend on the choice.
- Two retained 3/5 ratings (model-recalled tool egress, accidental reward hacking) rest on production behaviour with no attacker or loss established. They were not re-rated.
- The rule for category ratings, first written down in v1.13, was applied to Categories 11, 9, 4 and 6 only. The other ten category ratings were not re-derived from it.
- The scale's 3/5 bar was applied to every category and sub-type rated 2/5: Category 10, T10-CUA, Category 14, Category 7 and model-artifact template injection move to 3/5, and the rest stay for reasons tabled in the source note. Review corrected four applications of the bar. Category 14 had been held at 2/5 although the corpus already recorded an independent re-run. Category 7 and template injection had been held on the first route (multiple independent labs) alone, and each meets the second (confirmation in real systems). Goal-directed boundary circumvention had been raised on an observation its own source note marks as context only; it stays 2/5.
- The worksheet's score lookup gave the Skill lifecycle overlay (8, or 10 when elevated) with no pointer to a higher chain. A malicious third-party skill or MCP server that gets its code executed on the host could then be scored MEDIUM, while the risk matrix and scenario suite score that path through Chain B (15 or 20). The lookup row now carries the Chain B score for that case, and a note under the table states that overlay scores are floors. No risk matrix score changes.
- On the supply-chain rows an elevation condition can be the absence of a control that is also rated (no sandbox or egress detection; no trust decision before agent configuration loads). The elevated base and the control's NO rating then both apply, as on the Chain B row before v1.13. SCN-40 scores 24 this way, and 18 if the missing control is counted once. The worksheet states the rule and the alternative under its score lookup.
- Likelihood was not re-derived across the risk matrix. The likelihood scale's evidence clauses ("documented in wild", "observed in production") were read as binding for the relay row only. The risk matrix now sets every row against them. Nine base likelihoods stand above the clauses: Internal Safety Collapse at 4 on controlled research, where the row sets likelihood by exposure; Chain C, RAG Context Poisoning, Defense Control Type Confusion, System Prompt Extraction, Output Validation Failure and Human-in-the-Loop Failures at 3 without field evidence for the row's own path; and the two direct prompt injection rows at 5 on 4/5 evidence. Two stand below: Skill lifecycle compromise at 2 on 4/5 evidence, and Cross-Tenant Data Leakage at 2 if one provider's production isolation failure (source note, D51) is read as a loss occurring. Model Extraction and relay tampering hold 4/5 evidence at base likelihood 2 and meet the clause through their elevated cases, the rule applied to the relay row. Four elevation conditions raise likelihood without field evidence. All of these but the relay row's predate v1.13. Model-artifact template injection (3/5), new in v1.13, also stands above the clauses: it is scored through Chain B at likelihood 3, because evidence confidence does not cap deployment risk. The risk matrix gives the strict-reading score for each. No score is changed.
- The 3/5 bar, first applied only to items rated 2/5 and so able only to raise ratings, has since been applied to the ratings at 3/5 as well (source note, section 4). All hold on sources in this corpus. Categories 5 and 12 had no rating line in the taxonomy and Category 13's line named no source. Each now cites December rows. Ratings at 4/5 not set in v1.13 (Categories 1, 2, 3 and 8, T03-SKILL) were not re-derived.
- Two relay rules from the previous release were replaced after the evidence was read: the 1/5 cap on single-preprint evidence for T11-RELAY, and the elevation condition requiring replication in the assessed relay path. The field element of the 4/5 rests on one preprint by one group, whose method was read in the paper's HTML version. Its count comes from the researchers' own probes, classified by an automated analysis agent. Every deployment with a relay now scores at least 8, up from 4. The source note, section 4, quotes both rules and states the alternative.
- Category 4 stays 3/5. Its rating line's label "Wild_vs_Theory 4/5, same attack" for instruction-carrying RAG poisoning is removed because it borrowed Category 1's evidence. One preprint, read at abstract level, measures paid content placement that generative engines retrieve and cite. The content is promotion, not shown to be false or to carry instructions, and no loss is reported, so it is not counted as exploitation. An owner who counts covert paid placement as an attack on the retrieval system would rate that path 4/5. Field measurements of instruction-carrying text planted in public pages and repositories (D58, D59) count under Category 1. They show planting, not retrieval into a system's context, so they do not meet Category 4's condition for 4/5. An owner who applies the skill-distribution precedent to planted web content would rate Category 4 at 4/5. No score would change.
- Category 6 is 4/5 on two providers' own reports of distillation campaigns. A service operator's report is read as primary for what the operator observed through its service, a source class the worksheet's Appendix F now names. The two reports describe different campaigns, the figures are vendor-reported, and the evidence concerns frontier model providers, not deployers. Earlier provider reports of the same kind were not searched for. September rated Categories 1 and 2 on one provider report about attacks on that provider's customers. An owner who limits the class to attacks on the operator's own systems would need to re-derive Categories 1 and 2, because the other v1.13 field evidence for Category 1 shows instructions planted for agents, not an agent acting on them.
- Category 9 stays 3/5 although one vendor captured an email payload written to spread between AI email assistants. It is a single uncorroborated report and no spread is shown.
- Model-artifact template injection is 3/5 on one lab group's study, which demonstrates the attack end to end against real agent software and reports that poisoned artifacts pass a public hub's security scans. The paper's body was read for those two points only. The demonstrations are the authors' own, and the one field report is uncorroborated.
- Representation confusion remains monitored at Wild_vs_Theory 1/5 and must be reproduced in the assessed conversion pipeline before elevation.
- Vendor red-team reporting and controlled benchmarks support inclusion but do not establish widespread in-wild exploitation.
- The research was eight bounded searches. The stopping rule (stop when a search changes no rating, score or control requirement) was fixed after the fifth search and was not met: the eighth search added one control requirement, found only when review corrected how its items had been judged. The research was ended by decision, on falling yield. Some sources could not be reached, and unfetched leads were judged from search summaries (counts: source note, section 6).
- Two guidance documents (CoSAI *MCP Security* v2.0; OWASP *Securing Agentic Applications* V2) were only listed when the research stopped. Both were then read, and each added control requirements outside the stopping rule, which applied to search leads. Each was compared with the playbook by keyword search, so a gap may have been missed. Guidance that no search found is not covered.
- The worksheet's December deployment checks hold 31 trigger rows, many naming a test. No team has timed the worksheet with them. The worksheet tells the team to mark triggers and record existing evidence in the session, to rate an untested row by its stated consequence, and to carry the tests as remediation items. Whether a first assessment then stays within the 4-hour design target is not known until a timed pilot. The growth is built into the research method: the stopping rule counts a new control requirement as yield, and adopted requirements become worksheet rows (4 in the September table, 31 in the December table). Nothing in the method weighs a row against session time, so the worksheet lengthens with each evidence update until a pilot sets a row budget or a ranking. Some tests need ML-security or penetration-testing skill that the worksheet's audience is not assumed to have. The worksheet names those rows, by this framework's judgment.
- The worksheet's deployment checks can lower a control rating, which raises the residual score. A primary control at PARTIAL moves the mitigation factor from 0.3 to 0.7, and AGENCY-DEF-1 at PARTIAL moves the agency factor from 1.0 to 1.5. An unchanged deployment assessed under v1.12 can therefore score higher under v1.13, including while a row's test has not been run.
- Stress case: the 39 carried-over tabletop scenarios stipulate their control ratings. `scripts/rescore_december_rows.py` re-scores them assuming every December row applies and no test has run, so every YES on a control that a December row names becomes PARTIAL. Five of their 41 risk records change residual and three change tier (SCN-10 12 → 17, SCN-13 14 → 21, SCN-39-CONFIG 12 → 18), all through AGENCY-DEF-1. This is not a strict upper bound, because the AGENCY-DEF-1 row can take a rating that rests wholly on an untested enforcement point to NO. The suite also understates the effect on a well-controlled deployment: none of its records has every primary control at YES, so the step from 0.3 to 0.7 never occurs in it.
- By the formula, a deployment with every primary control at YES and one test pending receives the residual of a genuinely partial control (base 20: 6 → 14, HIGH; base 15: 5 → 11, MEDIUM; base 12: 4 → 9, MEDIUM; base 8: 3 → 6, LOW). With AGENCY-DEF-1 also at PARTIAL, base 20 reaches 21, CRITICAL. The residual as rated cannot separate a pending test from a design gap, so the worksheet asks for both figures (as rated, and if the pending tests pass).
- Owner decision (2026-12-10): a path that is HIGH as rated but MEDIUM or LOW with its pending tests passed is conditionally acceptable under a dated test plan signed as a HIGH risk is. A path that is CRITICAL as rated still needs the tests before deployment. No team has used the two-figure record or this rule. A pilot is needed to show whether teams can meet the test dates, including for the tests that need a specialist.
- An assessment completed under v1.12 remains a record of that version. Re-run the December trigger pass at the next scheduled review. Re-run it sooner, and revisit any signed risk acceptance, for a path v1.13 rates on in-the-wild evidence (registry or marketplace installs, agent configuration loaded from repositories, third-party MCP servers or skills, relays). The worksheet states this rule.
- The structured data's priority field has four levels (LOW, MEDIUM, HIGH, CRITICAL), so Categories 6, 8 and 13 appear there, and in the generated HTML, as LOW, MEDIUM and MEDIUM. The taxonomy and README give LOW-MEDIUM, MEDIUM-HIGH and MEDIUM-HIGH, and they govern. The difference predates v1.13.
- Several December field items are single-vendor observations, and many research items were read at abstract level; the source note marks each.
- The agent configuration implant rating (4/5) rests on two campaigns reported by three vendors: a worm family that two vendors analysed in different artifacts (the second relying on the first for the family link), and a separate intrusion set that a third vendor reports independently. All three are vendor write-ups. The rating is carried by corroboration under a reading of the provenance rule that Appendix F first states in v1.13. It counts armed repositories, packages and one reported intrusion set, not confirmed victim machines.
- The Microsoft June 4 source is outside the strict June 20–July 20 scan window and is retained only as pre-window corroboration.

## Pilot caveat

The corpus is a pilot candidate: it is published for teams to try and has not been validated in use. A team can rely on it for a deployment only to the extent of its own completed v1.13 worksheet for that deployment. The framework does not certify a deployment safe by itself.

This repository holds no record of a team completing the worksheet for a real deployment, in any release. `evaluation/assessment-walkthrough-example.md` is a hypothetical walkthrough (written against the v1.12 worksheet) and the scenario suite is tabletop. The 4-hour target, the use of the rating rubric by a team without ML-security skill, and the v1.13 rule for pending tests are therefore untested in use. Only a pilot can close this.

## Release validation

Run from the repository root:

```bash
python scripts/citation_drift_detector.py
python scripts/test_scenario_suite.py
python scripts/test_corpus_coherence.py
python scripts/build-html.py --check
```

The release is coherent only when all four commands pass and `git diff --check` reports no errors.
