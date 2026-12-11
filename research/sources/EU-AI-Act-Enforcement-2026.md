# EU AI Act Enforcement State (2026)

**Source Type:** Regulatory analysis / Policy tracker
**Date:** June 2026
**URLs:**
- https://artificialintelligenceact.eu/the-act/high-level-summary/
- https://artificialintelligenceact.eu/tracker/
- https://www.covington.com/enforcement-tracker
- https://www.globalcompliancenews.com/2025/03/05/37778/
- https://www.reuters.com/sustainability/ai-laws-regulation-global-tracker/
- https://www.emergo.com/en/blogs/eu-ai-act-in-force-an-overview-of-requirements-and-obligations
- https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- https://digital-strategy.ec.europa.eu/en/policies/gpai

**Confidence:** High for the dates in the December correction (official EU sources); the June figures in section 3 were not re-verified

## Correction — 2026-12-10

The June version of this note had the omnibus status and several dates wrong. Verified against the Parliament's procedure file 2025/0359(COD) and the Commission's AI Act page on 2026-12-10 (see `research/sources/Landscape-Update-2026-12.md`, F03):

- The "AI Omnibus" is Regulation (EU) 2026/1744. 7 May 2026 was the political agreement, not Council adoption. Council adopted the act on 29 June 2026; it was published in the Official Journal on 24 July 2026 and entered into force on 27 July 2026.
- High-risk obligations apply from **2 December 2027** for Annex III use cases and **2 August 2028** for Annex I regulated products. These are fixed dates as stated by the Commission.
- GPAI model obligations have applied since **2 August 2025**. **2 August 2026** is when the AI Office and member-state authorities became responsible for supervision and enforcement, including the AI Office's enforcement powers over GPAI models.
- The first harmonised standard, EN 18286:2026, covers the Article 17 quality management system only.
- No fine or formal proceeding under the AI Act was found as of 2026-12-10.

## Key Claims

### 1. GPAI Model Obligations: applicable since August 2, 2025; enforcement powers from August 2, 2026
- EU AI Act entered into force August 1, 2024
- GPAI model provider obligations (Articles 53–55) applicable since Aug 2, 2025; AI Office enforcement powers from **Aug 2, 2026**
- Model providers must provide: technical documentation, training content summaries (copyright), model evaluation results, adversarial testing documentation, cybersecurity safeguards
- High-capability model providers must also perform adversarial testing and report systemic risks
- Fines: up to €15M or 3% of global turnover (whichever higher)

### 2. High-Risk AI: December 2, 2027 (Annex III) and August 2, 2028 (Annex I)
- Set by Regulation (EU) 2026/1744, in force since July 27, 2026 (see the correction above)
- **May 7, 2026:** political agreement on the omnibus; **June 29, 2026:** Council adoption
- The June claims of a "42-month transition" and of simplified conformity assessment were not confirmed against the adopted text and are withdrawn

### 3. Member State Implementation: Lagging
- 10/27 member states have established competent authorities (Art. 68)
- 8/27 have designated national supervisory authorities
- 11/27 nominated notifying authorities
- (June figures above not re-verified in December.) The June claim that member-state enforcement was delayed to August 2, 2027 is withdrawn; see the correction above

### 4. Scope and Enforcement Gap
- The regulation is in force since Aug 2024
- Annex III high-risk obligations apply more than three years after the Act entered into force
- Non-compliance: administrative fines under Article 99 (see `synthesis/risk-matrix.md`); the June statement about criminal penalties is withdrawn as unverified
- Key implication: organizations building high-risk AI systems have limited near-term regulatory pressure

## Relevance to Threat Model

### Direct Impacts
- **GPAI providers**: obligations on documentation, evaluation and cybersecurity applicable since Aug 2, 2025; AI Office enforcement from Aug 2, 2026
- **High-risk AI deployers**: delayed enforcement creates compliance gap — systems may be deployed without meeting standards
- **Foundation model developers**: training data transparency, copyright compliance, safety testing documentation required

### Indirect Impacts on Defense Strategy
- GPAI model-level security obligations (adversarial testing, cybersecurity) align with threat model defense recommendations
- Member state implementation lag means cross-border enforcement inconsistent
- Omnibus simplification may reduce compliance burden for lower-risk systems
- Organizations should not wait for enforcement — compliance gap is itself a risk factor

### Connection to Existing Threat Model
- Supports defense controls D5.2.2 (Adaptive Output Filter), D5.3.3 (Audit Trail), D5.7.1 (Adversarial Testing)
- Aligns with existing regulatory controls for banking, insurance, healthcare
- GPAI cybersecurity requirements create legal basis for model hardening investments

## Open Questions
- (Resolved 2026-07: the omnibus was adopted as Regulation (EU) 2026/1744.)
- What specific adversarial testing standards will GPAI providers be held to?
- How will member states enforce penalties on non-EU model providers?
- Does "cybersecurity safeguards" in Art. 55 include specific requirements for model isolation, access control, or monitoring?
