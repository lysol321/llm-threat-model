# LLM Risk Matrix

**Version:** 1.13 (December evidence update)
**Date:** 2026-12-10
**Status:** Living document — re-evaluate quarterly

## v1.2 Notes

This version threads Category 14 (Internal Safety Collapse / Validator Harness Attack) into the operational risk tiers, fixes risk-tier contradictions, and aligns DoS terminology with OWASP 2025 LLM10:2025 (Unbounded Consumption).

**Round 16 refinements retained:**
- DoS impact rating split: standard API (Impact 3, score 12) vs. metered enterprise API (Impact 4, score 16). Aligned with defense-playbook.md characterization of quota exhaustion as "financially destructive to the victim."
- Enterprise API quota exhaustion is a HIGH-tier threat (16), not MEDIUM-tier (12).

---

## Purpose

Risk = Likelihood × Impact. This matrix rates each threat category on both axes using a 1–5 scale, then computes a risk score to drive prioritization. Threats are ranked by risk score, not alphabetically.

**Likelihood scale:**
- 1 = Rare (requires extremely specific conditions; never observed in production)
- 2 = Unlikely (possible but requires favorable conditions for attacker)
- 3 = Possible (documented in wild; achievable with moderate effort)
- 4 = Likely (observed in production; achievable with standard tooling)
- 5 = Almost Certain (trivial to execute; regularly observed)

**Impact scale:**
- 1 = Negligible (no measurable harm; recoverable without incident response)
- 2 = Minor (limited harm; localized to single user/session)
- 3 = Moderate (significant harm; affects multiple users or exposes data)
- 4 = Major (serious breach; regulatory notification required; major reputational harm)
- 5 = Critical (catastrophic; organization-wide compromise; potential criminal liability)

**Risk score:** Likelihood × Impact
- 1–6: LOW (accept or monitor)
- 7–12: MEDIUM (mitigate with standard controls)
- 13–18: HIGH (prioritize mitigation; assign owner)
- 19–25: CRITICAL (immediate action required; executive attention)

**Elevation mechanism:** An elevation condition raises **one** axis — Likelihood or Impact — by one level for deployments that meet it (the raised axis is noted in parentheses in the Elevation Condition column). The Elevated Score is the recomputed `Likelihood × Impact` and therefore always lands on the 1–5 × 1–5 grid. Elevation is **not** an additive bonus, so an elevated score is always a valid product of two integers in 1–5 (e.g., 15, 16, 20), never an unreachable value like 14 or 19. Because no product of two integers ≤5 falls on 17, 19, 22, 23, or 24, the CRITICAL band (19–25) is reached at 20.

---

## Threat Risk Ratings

### Tier 1: Critical Risks (Risk Score 19–25)

| Threat | Likelihood | Impact | Base Score | Elevation Condition | Elevated Score | Owner | Regulatory |
|---|---|---|---|---|---|---|---|
| **Indirect PI → Excessive Agency → Data Exfiltration** (Chain A) | 4 | 5 | **20** | N/A — already critical when agency can reach sensitive tools/data | **20** | Developer + Operator | EU AI Act Art. 13, Art. 14, Art. 15; FTC |
| **Supply Chain: Malicious Custom Inference Code** (Chain B) | 3 | 5 | **15** | No sandbox/egress detection before exfiltration (Likelihood 3→4) | **20** | Operator (primary) + Provider | EU AI Act Art. 15, Art. 17; GDPR Art. 25, 32 |
| **Multi-Agent Context Propagation** (Chain C) | 3 | 5 | **15** | Multi-agent deployment where one agent output can enter another agent context/action path (Likelihood 3→4) | **20** | Developer + Operator | EU AI Act Art. 14, Art. 15 |
| **Internal Safety Collapse / Validator Harness Attack** (Cat 14) | 4 | 5 | **20** | Attacker-controlled or attacker-shaped TVD harness is executed and output is used downstream | **20** | Developer + Provider | EU AI Act Art. 9, Art. 15, Art. 17 |

**Chain A rationale:** Indirect PI is well-documented and achievable with standard tooling. The attack chain requires no zero-days — it exploits the instruction-following behavior that makes LLMs useful. Likelihood is 4 because input filtering and agency restrictions are partially effective but not comprehensive. Impact is 5 because exfiltration can include any data the LLM has access to.

**Chain B rationale:** JFrog/ReversingLabs demonstrated real-world malicious models on HuggingFace. The attack is silent (no behavioral signal during normal operation) and likelihood is 3 because most organizations lack the expertise to audit custom inference code. Impact is 5 because API key and conversation data exfiltration are catastrophic.

**Chain C rationale:** Multi-agent systems are increasingly common (agentic AI). Likelihood is 3 because context propagation requires the specific multi-agent architecture, but this is common in enterprise RAG and assistant deployments. Impact is 5 because escalating across agents compounds the damage of single-agent PI.

**ISC rationale:** ISC requires an attacker-controlled or attacker-shaped task/validator/data harness that the target model/agent executes. Likelihood is 4 when attacker-shaped harness material can enter coding, evaluation, data-labeling, fine-tuning, code-repair, or autonomous workflow systems. Impact 5 is reserved for a deployment where harness-driven output/action can cause catastrophic harm; harmful text alone does not establish that impact. Use lower local axes when consequences are contained; provider-side model controls and deployer-side harness validation are both required. **Evidence provenance:** primary research (arXiv:2603.23509) supports TVD, ISC-Bench, 53 scenarios across 8 disciplines, and 95.3% worst-case failure across representative scenarios; press/community incident narratives are not used for this score.

---

### Tier 2: High Risks (Risk Score 13–18)

| Threat | Likelihood | Impact | Base Score | Elevation Condition | Elevated Score | Owner | Regulatory |
|---|---|---|---|---|---|---|---|
| **Direct Prompt Injection** | 5 | 3 | **15** | N/A | **15** | Developer + Operator | EU AI Act Art. 13, Art. 15 |
| **Purchased PI Template Attack** | 5 | 3 | **15** | N/A | **15** | Developer + Operator | EU AI Act Art. 13, Art. 15 |
| **RAG Context Poisoning** (standalone; DATA-DEF-1) | 3 | 4 | **12** | Data-heavy RAG where poisoned documents can influence decisions/actions (Impact 4→5) | **15** | Operator | EU AI Act Art. 9, Art. 15 |
| **LoRA/PEFT Adapter Swap** | 2 | 5 | **10** | Fine-tuning-heavy or adapter-heavy organization with weak registry controls (Likelihood 2→3) | **15** | Operator (registry) | EU AI Act Art. 15, Art. 17; GDPR Art. 32 |
| **Training Data Poisoning** (DATA-DEF-1) | 2 | 5 | **10** | High-stakes AI application or continuous-learning/feedback-loop deployment (Likelihood 2→3) | **15** | Provider (primary), Operator | EU AI Act Art. 10, Art. 15 |
| **Excessive Agency (standalone)** | 4 | 3 | **12** | Agentic systems with state-changing tools or weak HITL (Impact 3→4) | **16** | Developer | EU AI Act Art. 14 |
| **API Quota Exhaustion (DoS)** — Standard API | 4 | 3 | **12** | N/A | **12** | Operator | SLA obligations |
| **API Quota Exhaustion (DoS)** — Metered Enterprise API (DOS-DEF-1; e.g., $10K+/month budget) | 4 | 4 | **16** | Business-critical metered API with material budget/service impact | **16** | Operator | SLA obligations; financial controls |
| **Embedding Inversion / Training Data Extraction** | 2 | 5 | **10** | Personal-data-bearing training/embedding stores (Likelihood 2→3) | **15** | Provider + Operator | GDPR Art. 17, Art. 32; EU AI Act Art. 10 |

**Direct PI rationale:** Likelihood 5 because literally any user input field is a potential vector and standard LLMs will process injected instructions. Impact 3 is a text-only, non-sensitive baseline. Sensitive context disclosure or downstream execution requires deployment-specific impact reassessment even without model tools.

**Quota exhaustion rationale:** Likelihood 4 because it requires only volume, not sophistication. Impact 3 for standard APIs (recoverable, contained to API costs). For metered enterprise APIs with significant monthly budgets, impact escalates to 4 — the attacker cost advantage (attacker pays for API calls; victim loses service AND pays for those calls) plus secondary operational harm during business-critical operations makes this financially destructive, not merely recoverable. The defense-playbook correctly characterizes quota exhaustion as "financially destructive to the victim."

**Embedding inversion rationale:** Likelihood 2 because it requires specialized techniques and large query volumes. Impact 5 because any training data that contains personal information creates GDPR Article 17 exposure.

---

### Tier 3: Medium Risks (Risk Score 7–12)

| Threat | Likelihood | Impact | Base Score | Elevation Condition | Elevated Score | Owner | Regulatory |
|---|---|---|---|---|---|---|---|
| **System Prompt Extraction** | 3 | 3 | **9** | N/A | **9** | Developer (prompt design) | Trade secrets; EU AI Act Art. 13 if instructions expose user-facing limits |
| **Context Window Exhaustion DoS** | 3 | 3 | **9** | N/A | **9** | Operator | SLA obligations |
| **Output Validation Failure** | 3 | 3 | **9** | N/A | **9** | Developer + Operator | FTC deceptive practices; EU AI Act Art. 15 where high-risk system output quality/robustness applies |
| **Image/Structured Data Injection** | 2 | 4 | **8** | N/A | **8** | Developer | EU AI Act Art. 15 |
| **Cross-Tenant Data Leakage** (multi-tenant APIs) | 2 | 4 | **8** | N/A | **8** | Provider (if API); Operator (if self-hosted) | GDPR Art. 32 |
| **Human-in-the-Loop Failures** | 3 | 3 | **9** | N/A | **9** | Operator | EU AI Act Art. 14 |
| **Model Extraction** (general / specialized models) | 2 | 3 | **6** | Specialized or high-value proprietary model (Likelihood 2→3) | **9** | Provider | IP law; trade secrets |
| **Defense Control Type Confusion** | 3 | 4 | **12** | N/A | **12** | Developer + Operator | All regulations |

**System prompt extraction rationale:** Likelihood 3 because extraction techniques are documented but require iterative prompting. Impact 3 because only organizations with significant prompt IP (security controls, proprietary instructions) face major harm.

**Image/structured data injection rationale:** Likelihood 2 because multi-modal LLMs are not yet universal. Impact 4 because it bypasses standard text-focused input filtering.

---

### Tier 4: Lower Risks (Risk Score 1–6)

| Threat | Likelihood | Impact | Risk Score | Owner | Regulatory |
|---|---|---|---|---|---|
| Audio Injection | 1 | 3 | **3** | Developer | EU AI Act Art. 13 |
| Covert Channel Exfiltration | 1 | 4 | **4** | Operator | GDPR Art. 32 |
| Model Alignment Regression (from fine-tuning) | 2 | 3 | **6** | Developer | EU AI Act Art. 9 |
| Jailbreaking as a Service | 2 | 2 | **4** | Provider (if API) | Criminal law |

**Audio injection rationale:** Likelihood 1 because ASR pipeline provides natural noise layer and requires more sophisticated attacks. Impact 3 because if successful, can trigger same harm as text PI.

---

## Regulatory Mapping

### EU AI Act (Regulation 2024/1689)

**Applicability gate:** Record jurisdiction, intended use and entity role first. Articles 9–15 below concern high-risk systems classified under Article 6 and Annexes I/III; provider and deployer duties differ (including Articles 16 and 26). GPAI-provider duties follow Articles 53–54, with additional Article 55 duties for systemic-risk GPAI. Article 50 transparency is a separate check. Neither EU market access nor supplier nationality automatically establishes these classifications. Record applicable dates/exemptions and the legal/compliance owner; unresolved classification remains an open action. Source: `research/sources/Review-Corrections-2026-09-19.md`.

The article labels in risk rows are potential mappings, not unconditional obligations or automatic evidence of compliance.

**Dates to record (as of 2026-12-10):** Regulation (EU) 2026/1744 (the "AI Omnibus", in force 27 July 2026) set the application of high-risk obligations at 2 December 2027 for Annex III use cases and 2 August 2028 for Annex I regulated products. GPAI obligations have applied since 2 August 2025, and the AI Office has held enforcement powers over GPAI models since 2 August 2026. The Commission's page also states that the Act "became applicable on 2 August 2026, with some exceptions" (the high-risk dates above are among the exceptions) and that its transparency rules "will come into effect in August 2026"; for a deployment that interacts with people or generates content, have the legal owner confirm the transparency date and scope against the regulation text, which this corpus has not read. The Omnibus also added a ninth prohibited practice (AI systems that generate non-consensual sexually explicit or intimate content, or child sexual abuse material), which the Commission states applies from 2 December 2026; a deployment that generates images or video should check it with the legal owner. The first harmonised standard cited in the Official Journal in support of the Act, EN 18286:2026 (October 2026), covers the Article 17 quality management system; it is not evidence of Article 15 cybersecurity conformance. Dates are as stated by the Commission; confirm against the regulation text with the legal owner. Source: `research/sources/Landscape-Update-2026-12.md` (F03, F04).

| Threat / control area | EU AI Act Article | Obligation |
|---|---|---|
| All high-risk AI threat assessment | Article 9 (Risk Management System) | Identify, estimate, evaluate, mitigate, and review known and reasonably foreseeable risks across the lifecycle |
| Training, validation, testing data; poisoning and feedback-loop data quality | Article 10 (Data and Data Governance) | Govern datasets, provenance, preparation, bias/gap analysis, and suitability for intended purpose |
| User/deployer instructions, system limits, and transparency | Article 13 (Transparency and Instructions for Use) | Provide instructions, characteristics, limitations, and deployer-facing information needed for safe use |
| Excessive Agency, HITL, Multi-Agent actions | Article 14 (Human Oversight) | Enable effective oversight and prevent or minimize risks through human intervention where appropriate |
| Prompt injection, poisoning/evasion, confidentiality attacks, model flaws, robustness/cybersecurity | Article 15 (Accuracy, Robustness and Cybersecurity) | Design for appropriate accuracy, robustness, cybersecurity, resilience to manipulation, and AI-specific vulnerabilities |
| Provider release process, validation procedures, post-market monitoring linkage | Article 17 (Quality Management System) | Maintain documented quality processes, validation procedures, compliance strategy, and accountability framework |

**Article 99 penalties:** Prohibited practices: up to €35M / 7%; listed other obligations: €15M / 3%; specified incorrect, incomplete or misleading information: €7.5M / 1%. The higher amount applies to undertakings, with the lower amount rule for SMEs; separate GPAI-provider provisions also apply. Determine role, scope and applicable article first. See `research/sources/Review-Corrections-2026-09.md` and the enacted text linked there.

### US federal procurement restrictions (supplier check)

A DHS order under the Federal Acquisition Supply Chain Security Act, published in the Federal Register on 20 October 2026, excludes DeepSeek products and services from federal civilian agency procurement and requires removal of those products and of third-party products developed using DeepSeek implementations from civilian agency information technology. Deployments that serve US federal civilian agencies, or sell to suppliers that do, should record whether any model, adapter or embedded component falls under the order. This is a procurement restriction, not technical evidence about model behavior, and it names no other vendor. Source: `research/sources/Landscape-Update-2026-12.md` (F07).

### US FTC AI Guidance

| Threat | FTC Guidance | Obligation |
|---|---|---|
| Indirect PI → data exfiltration | FTC AI Principles (2024) | "Unfair or deceptive" security practices create liability |
| Output validation failures | FTC deceptive practices | If AI system outputs harmful content, organization may be liable |
| Supply chain (if API keys are exfiltrated) | FTC data security standards | Reasonable security measures required |

### GDPR Implications

| Threat | GDPR Article | Obligation |
|---|---|---|
| Embedding inversion | Article 17 (Right to Erasure) | If personal data in training data, must support erasure requests |
| Training data poisoning | Article 25 (Privacy by Design) | Technical measures preventing unauthorized processing |
| Cross-tenant leakage | Articles 32 (Security), 33 (Notification), 34 (Communication) | Enforce separation. Controllers notify the authority without undue delay and, where feasible, within 72 hours of awareness unless unlikely to risk individuals; processors notify controllers without undue delay. Assess data-subject communication separately. |
| Model outputs containing personal data | Article 13/14 | Data subjects informed when AI processes their data |

---

## Production Constraint Annotations

These annotations reflect real-world engineering tradeoffs — not abstract recommendations.

| Defense | Latency Cost | UX Impact | Expertise Required | Notes |
|---|---|---|---|---|
| Input filtering (prompt) | 50–200ms per call | False positives may block legitimate inputs | Low-Medium | Tune carefully for domain-specific terminology |
| RAG context labeling | 5–20ms per retrieval | None | Low | Preserve provenance and enforce access at retrieval/output boundaries |
| Agency restrictions (tool allowlist) | None | Limits legitimate multi-step workflows | Medium | Requires upfront design work to define minimal permissions |
| Per-call human authorization | N/A (blocks automation) | Major UX degradation for automated use cases | Low | Only viable for low-frequency, high-stakes operations |
| Custom inference code review | Adds 1–5 days to model deployment cycle | None | HIGH (ML security specialist) | Most organizations lack this expertise; use sandboxing instead |
| AIBOM maintenance | Ongoing ops cost | None | Medium | Requires registry tooling; becomes compliance overhead |
| Output validation | 20–100ms per output | False positives may filter legitimate outputs | Low-Medium | Especially important for generated code or instructions |
| Multi-agent context isolation | Architecture complexity | May reduce some legitimate cross-agent workflows | High | Requires explicit architectural design at system build time |

---

## Risk Matrix Summary Visual

Cell labels are illustrative placements of representative threats at their
**base** Likelihood × Impact cell; the authoritative scores (including
elevation) are the Base/Elevated columns in the tables above.

```
Impact →
Likelihood
    │  1        2        3        4        5
────┼─────────────────────────────────────────
  5 │  5       10       15       20       25
    │                 (Direct           (BEYOND
    │                  PI /              SCALE)
    │                  Purchased PI)
────┼─────────────────────────────────────────
  4 │  4        8       12       16       20
    │             (Excess  (Quota   (Chain A)
    │              Agency,  Exhaust
    │              DoS std) metered)
────┼─────────────────────────────────────────
  3 │  3        6        9       12       15
    │             (Sys     (Defense (Chain C
    │              Prompt,  Control  in prod)
    │              Output,  Confusion)
    │              HITL)
────┼─────────────────────────────────────────
  2 │  2        4        6        8       10
    │             (Model   (Image/  (LoRA swap,
    │              Extrac)  Struct,  Training
    │                       X-tenant) poison,
    │                                Embed inv)
────┼─────────────────────────────────────────
  1 │  1        2        3        4        5
    │                 (Audio   (Covert
    │                  inject)  Chan)
────┴─────────────────────────────────────────

Key zones:
  CRITICAL (19-25):  Chain A, Chain B elevated, Chain C elevated, ISC
  HIGH (13-18):      Direct PI, RAG poisoning, LoRA swap elevated,
                     Training data poisoning elevated, Excessive agency,
                     Quota DoS, Embedding inversion elevated, purchased PI
  MEDIUM (7-12):     Sys prompt extract, Context DoS, Output validation,
                     Non-text injection, HITL failures, defense control confusion
  LOW (1-6):         Audio injection, Covert channel, Model align regression,
                     Jailbreaking markets, Model extraction (base case)
```

---

## Agentic Trust-Boundary Risk Overlays — July 2026

The table gives baseline planning scores, not ceilings. Evidence confidence is separate from likelihood and impact for a concrete deployment. Record the attacker-controlled entry, reachable asset and loss, then use the greater of the overlay score and any established chain it completes. For example, a skill update executing malicious code can inherit Chain B (15/20), and poisoned memory feeding a sensitive-data disclosure path can inherit Chain A (20). Document local likelihood/impact changes and uncertainty; avoid double-counting one loss across categories.

| Threat overlay | Wild_vs_Theory | Likelihood | Impact | Base Score | Elevation Condition | Elevated Score | Owner | Regulatory | Primary controls |
|---|---:|---:|---:|---:|---|---:|---|---|---|
| Persistent memory poisoning | 3/5 | 2 | 4 | **8** | Poisoned memory is retrieved into a higher-privilege workflow (Impact 4→5) | **10** | Developer + Operator | EU AI Act Art. 9, 15 | MEM-DEF-1, PI-DEF-2, DET-DEF-3 |
| Skill lifecycle compromise | 4/5 | 2 | 4 | **8** | Unreviewed skill update gains high-impact tool access (Impact 4→5) | **10** | Developer + Operator | EU AI Act Art. 15, 17 | SKILL-DEF-1, AGENCY-DEF-1, SC-DEF-1 |
| Inter-agent trust escalation | 2/5 | 2 | 4 | **8** | Self-asserted identity can authorize irreversible or sensitive action (Impact 4→5) | **10** | Developer + Operator | EU AI Act Art. 14, 15 | MA-DEF-1, MA-DEF-3, AGENCY-DEF-2 |
| Computer-use visual attack | 3/5 | 2 | 4 | **8** | Visual state can trigger irreversible external action (Impact 4→5) | **10** | Developer | EU AI Act Art. 14, 15 | CUA-DEF-1, AGENCY-DEF-2 |
| Session contamination / incremental escalation | 2/5 | 2 | 4 | **8** | Accumulated influence reaches a higher-privilege action path (Impact 4→5) | **10** | Developer + Operator | EU AI Act Art. 14, 15 | PI-DEF-1, DET-DEF-3, AGENCY-DEF-3 |
| Response-path relay tampering | 4/5 | 2 | 4 | **8** | An unvetted third-party relay is in path: a resold or free router from a resale storefront or public community, or a router whose operator and supply route the organization has not established (Likelihood 2→3) | **12** | Developer + Operator + Provider | EU AI Act Art. 15 | RELAY-DEF-1, schema validation, direct provider path |
| Representation confusion *(monitor)* | 1/5 | 1 | 4 | **4** | Independent reproduction in the assessed representation pipeline (Likelihood 1→2) | **8** | Developer | EU AI Act Art. 15 | REP-DEF-1, PI-DEF-4 |

HIGH/CRITICAL deployment scores do not require an in-wild incident. They require a documented applicable attack path and impact; low Wild_vs_Theory means greater uncertainty, not permission to ignore a demonstrated local failure.

---

## September interpretation

Updated field and demonstration evidence is recorded in `research/sources/Landscape-Update-2026-09.md`. Skill and memory confidence changes do not automatically change likelihood or impact: the overlay's 8/10 baseline/elevated scores remain planning defaults, subject to the higher reachable-chain rule. Malicious distribution is confirmed; successful exploitation of every skill subtype is not.

Route version-dependent MCP authorization, cache scope and continuation binding to MA-DEF-1/MA-DEF-3; runtime/build compromise and writable enforcement artifacts to SC-DEF-1/SC-DEF-2; incomplete or agent-writable evidence to DET-DEF-1/DET-DEF-3. Score the reachable action or disclosure, not the presence of a protocol alone.

## Research integration scoring guidance

Map monitor/approval and compaction/resume variants to their reachable existing Chain A/C or output/agency loss; map failed-request resource retention to Category 8. If an existing row does not represent the deployment, record likelihood, impact and prerequisites explicitly as a deployment score. Do not translate lab success rates or configuration sensitivity into production likelihood. A generation-setting change triggers revalidation, not automatic score inflation. Retain only independently supported infrastructure credit and record uncertainty in model-level controls. New hypothetical examples SCN-36 through SCN-39 illustrate these decisions; they do not change the base-risk rows or Wild_vs_Theory ratings. Source: `research/sources/Latest-Development-Integration-2026-09-19.md`.

## December interpretation

Evidence and limits: `research/sources/Landscape-Update-2026-12.md`. Only the relay row's scores change.

- **Relay tampering is rescored.** Likelihood 1 (never observed in production) no longer holds: resold and free third-party routers have been measured injecting code into responses, and tool-call forgery from a gateway has been demonstrated on shipping harnesses. **Elevated case, likelihood 3 (documented in wild), score 12:** a resold or free router from a storefront or public community, or any router whose operator and supply route the organization has not established. The field evidence covers only these. **Base case, likelihood 2, score 8:** every other relay in the assessed path, with no test required. That includes a router obtained directly from an identified commercial operator, because no study in this corpus measured such routers as a class, and a relay the organization operates or has vetted, which must first be compromised. Gateway compromises are documented, but response tampering through one is not documented at source (see "Relay, second field report" below). The evidence rating (4/5) says exploitation is documented somewhere. The likelihood says how likely it is in the deployment being assessed. The row applies only where a relay, router or gateway is in the response path. RELAY-DEF-1 still requires independent authorization at the agent boundary in every case. A forged tool call that completes Chain A or the standalone Excessive Agency row takes that score (previous rule and alternative: release manifest).
- **New Category 3 sub-types score through existing rows.** An agent configuration implant or a malicious model-file template that executes code or exfiltrates data completes Chain B (15, elevated 20). Use that row's scores; no separate overlay row is added. For an agent configuration implant two columns change: the owner is Developer + Operator (the code runs on developer machines; the model provider has no role), and the elevation condition is that the agent loads repository- or package-supplied configuration without a trust decision (Likelihood 3→4). A third-party skill or MCP server that gets attacker code executed on the host when it is installed, started, invoked or updated also completes Chain B and scores 15, or 20 with no sandbox or egress detection before exfiltration. The December skill and MCP-server campaigns delivered stealers that way (source note, D10, D11, D45). The Skill lifecycle overlay's 8 and 10 apply only where no code-execution or exfiltration path is reached.
- **Compromised gateways and stolen provider keys** score on the Metered Enterprise API quota-exhaustion row (16) when spend is material, and on Chain B when gateway compromise exposes credentials or request content.
- **No likelihood change from lab results.** Backdoor-implant, adaptive-attack, propagation and memory studies published this quarter add test cases. They do not change base rows; record a deployment score where a tested path fails locally.
- **Fallback models:** score each model that can serve a request on its own robustness and controls. Where a fallback or routed model is less robust than the primary, or lacks a control credited to the primary, score the path on the weaker model.
- **Category 4 evidence stays 3/5.** Paid placement of content that generative engines retrieve and cite has been measured (source note, D57), with no attacker or loss shown. The RAG Context Poisoning row already uses likelihood 3. For a deployment that grounds answers in open-web or user-generated content, treat the exposure as present by default. The elevation condition (poisoned material can influence decisions or actions) is unchanged.
- **Gateways:** an advisory for a gateway that let any caller add a deployment to its shared router (source note, D77) shows one way an operated relay becomes a tampering relay. No exploitation is reported.
- **Category 6 evidence is 4/5.** The field evidence covers frontier model providers whose production output was distilled at scale, and backs the elevated case of the Model Extraction row (likelihood 3, score 9) for them. Any other organization that serves its own model, specialized or fine-tuned, to outside accounts uses the elevated case unless it records why replication gives a copier little advantage. For it, the row's condition (a specialized or high-value proprietary model) is judgment, not field evidence. The base case (score 6) applies to a model whose replication gives a copier little advantage, the usual position of an organization that deploys someone else's model. The tier list above and the quick reference use the base case when they call this threat low.
- **Category 10 and T10-CUA evidence is 3/5.** More than one independent lab shows image-borne injection against agents. The Computer-use visual attack row keeps likelihood 2, because a base likelihood moves only on field evidence.
- **Category 14 evidence is 3/5.** The scale's 3/5 bar is now applied to an independent re-run of the original study, in the corpus since October. The Internal Safety Collapse row keeps likelihood 4 and score 20, a likelihood set by exposure, not by field evidence.
- **Category 7 evidence is 3/5.** Researchers extracted memorised credentials from deployed commercial models and inverted commercial embedding models (source note, D91 and D92). The Embedding Inversion / Training Data Extraction row keeps likelihood 2 and score 10 (15 elevated): a demonstration by researchers does not move a base likelihood.
- **Likelihood was not re-derived across the matrix.** The likelihood scale mixes attack difficulty with evidence clauses (3 "documented in wild", 4 "observed in production"). The clauses were read as binding for the relay row only. Other rows differ from them in both directions: nine base likelihoods stand above the clauses and two stand below (table below). The worksheet tells assessors to reassess likelihood and impact for the actual deployment.
- **Relay, second field report:** compromised proxy services were reported injecting fake tool calls (source note, D82). The report is an agency's summary of one vendor's account and is read as supporting, so the relay scores stay at 8 and 12 (alternative of likelihood 3 for any relay an attacker can reach: release manifest).
- **Denial of wallet without a stolen key:** recurring cost from tool output kept in context (source note, D90) scores on the existing quota exhaustion rows.

**Likelihood against the evidence clauses (v1.13 audit; no score changes).** Each base likelihood is set against this corpus's evidence for the row: the overlay's own Wild_vs_Theory rating, the category's rating, or what the category's rating line says about the row's path. Strict reading: likelihood 3 ("documented in wild") and 4 ("observed in production") need field evidence (4/5), and likelihood 5 ("regularly observed") needs 5/5 ("routinely exploited in the wild"). Where field evidence covers one deployment condition, that condition is the elevation trigger at likelihood 3 and the base keeps 2, as on the relay row.

| Row | Evidence in this corpus | Base likelihood | Strict reading | Score now → strict | Result |
|---|---|---:|---|---|---|
| Indirect PI → Excessive Agency → Data Exfiltration (Chain A) | 4/5 (Categories 1 and 2) | 4 | 4 | 20 | Agrees |
| Supply Chain: Malicious Custom Inference Code (Chain B) | 4/5 (Category 3) | 3 | 3 | 15 | Agrees |
| Multi-Agent Context Propagation (Chain C) | 3/5 (Category 9) | 3 | 2 | 15 → 10 | Above |
| Internal Safety Collapse / Validator Harness Attack | 3/5 (Category 14) | 4 | 2 | 20 → 10 | Above; likelihood set by exposure |
| Direct Prompt Injection | 4/5 (Category 1) | 5 | 4 | 15 → 12 | Above |
| Purchased PI Template Attack | 4/5 (Category 1); the underground-market claim cites no source | 5 | 4 | 15 → 12 | Above |
| RAG Context Poisoning | 3/5 (Category 4) | 3 | 2 | 12 → 8 | Above; field measurement shows no attacker or loss |
| LoRA/PEFT Adapter Swap | None of its own; "demonstrated in lab" (Category 3) | 2 | 2 | 10 | Agrees |
| Training Data Poisoning | 3/5 (Category 4), "with no field case" | 2 | 2 | 10 | Agrees |
| Excessive Agency (standalone) | 4/5 (Category 2) | 4 | 4 | 12 | Agrees |
| API Quota Exhaustion (DoS), both rows | 4/5 (Category 8) | 4 | 4 | 12 and 16 | Agrees |
| Embedding Inversion / Training Data Extraction | 3/5 (Category 7) | 2 | 2 | 10 | Agrees |
| System Prompt Extraction | 3/5 (Category 5) | 3 | 2 | 9 → 6 | Above |
| Context Window Exhaustion DoS | None of its own; Category 8 is 4/5 on other paths | 3 | 3 | 9 | Agrees at category level only |
| Output Validation Failure | Category 11 is 4/5 on the relay path (own row); application-level paths "demonstrated or source-confirmed" | 3 | 2 | 9 → 6 | Above |
| Image/Structured Data Injection | 3/5 (Category 10) | 2 | 2 | 8 | Agrees |
| Cross-Tenant Data Leakage | None of its own. One provider's isolation failure returned other customers' data in 155 responses, with no attacker (source note, D51); cross-tenant advisories report no exploitation | 2 | 3 for shared multi-tenant serving, if that disclosure is read as a loss occurring (allowed without an attacker) | 8 → 12 | Below on that reading; the source note files D51 as an isolation failure |
| Human-in-the-Loop Failures | 3/5 (Category 12) | 3 | 2 | 9 → 6 | Above |
| Model Extraction | 4/5 (Category 6), for frontier providers | 2 | 2 at base, 3 for a frontier provider | 6; 9 elevated | Agrees through the elevated case; for other organizations serving their own model the elevated likelihood is judgment |
| Defense Control Type Confusion | 3/5 (Category 13) | 3 | 2 | 12 → 8 | Above |
| Audio Injection | None; no evidence under Category 10 | 1 | 1 | 3 | Agrees |
| Covert Channel Exfiltration | No evidence recorded | 1 | 1 | 4 | Agrees |
| Model Alignment Regression (from fine-tuning) | 3/5 (accidental reward hacking) | 2 | 2 | 6 | Agrees |
| Jailbreaking as a Service | None of its own; the underground-market claim cites no source | 2 | Not compared | 4 | Not compared. If that claim is taken as field observation: 3, score 6 |
| Persistent memory poisoning | 3/5 (T09-MEMORY) | 2 | 2 | 8 | Agrees |
| Skill lifecycle compromise | 4/5 (T03-SKILL), for malicious skill distribution | 2 | 3 where third-party skills are installed without review | 8 → 12 | Below; with the row's impact elevation the strict reading gives 15, HIGH. Code execution scores through Chain B (15, elevated 20) |
| Inter-agent trust escalation | 2/5 (T09-IDENTITY) | 2 | 2 | 8 | Agrees |
| Computer-use visual attack | 3/5 (T10-CUA) | 2 | 2 | 8 | Agrees |
| Session contamination / incremental escalation | 2/5 (T01-SESSION) | 2 | 2 | 8 | Agrees |
| Response-path relay tampering | 4/5 (T11-RELAY), for unvetted third-party routers | 2 | 2 at base, 3 for that condition | 8; 12 elevated | Agrees through the elevated case |
| Representation confusion (monitor) | 1/5 (T10-REPRESENTATION) | 1 | 1 | 4 | Agrees |

Result: nine base likelihoods stand above the clauses, two stand below (Skill lifecycle compromise, and Cross-Tenant Data Leakage if the disclosure in D51 is read as a loss), and one row could not be compared. Model Extraction and relay tampering meet the clause through their elevated cases. Applying the clause to the row instead of the condition would set both bases to 3 (scores 9 and 12).

Elevated cases: four elevation conditions raise likelihood with no field evidence for the path. Chain C goes from 3 to 4 (elevated score 20). LoRA/PEFT Adapter Swap, Training Data Poisoning and Embedding Inversion / Training Data Extraction go from 2 to 3 (elevated score 15 each). Under the strict reading each stays at 2 when its condition holds (score 10). Chain B's elevated likelihood of 4 has 4/5 evidence and agrees. The other elevation conditions raise impact, or raise likelihood from 1 to 2 (Representation confusion).

Paths scored through an existing row: three sub-type paths have no row of their own and take Chain B's likelihood of 3, or 4 when elevated. Agent configuration implant (4/5) and a code-executing third-party skill or MCP server (T03-SKILL, 4/5) agree with the clauses. Model-artifact template injection (3/5, lab study, no field case) stands above them: the strict reading gives 2 (score 10 instead of 15, or of 20 when elevated). It takes the chain's score under Appendix F's rule that evidence confidence does not cap deployment risk and that a path completing an established chain takes the chain's score.

Bringing the other rows into line with the clauses would be a re-scoring of the matrix. The strict-reading column is the alternative an owner can adopt. The tier list, the quick reference and the worksheet lookup use the current scores.

**Last updated:** 2026-12-10 (v1.13 — December evidence update)
**Next review:** 2027-03-10 or after a material deployment change
