# MITRE ATLAS (Adversarial Threat Landscape for AI Systems)

## Source Details
- **Type:** Threat intelligence framework
- **URL:** https://atlas.mitre.org/
- **Coverage:** 16 tactics, 137 techniques and 98 sub-techniques (`AML.T####`) as of data release v2026.11 (2026-11-27; earlier versions of this note said 14 tactics and 80+ techniques) targeting AI/ML systems (counts per the mitre-atlas/atlas-data release notes; evolve per release — verify against the live matrix; see wiki `threat-model/mitre-atlas-mapping`)
- **Confidence:** High

## Key Claims
- ATLAS documents real-world and research-based adversary TTPs targeting ML systems
- Modeled after MITRE ATT&CK matrix — familiar structure for security teams
- Covers full ML lifecycle: development, training, deployment, inference
- Specific LLM techniques: model poisoning, model replication, embedding extraction, prompt injection, jailbreaking

## Relevance
The canonical threat intelligence framework for AI system threats. Provides structured taxonomy for red-teaming and threat modeling LLM deployments.

## Open Questions
- ATLAS coverage of agentic/multi-agent LLM systems is still maturing
- Attribution to specific threat actors is not yet well-developed (as of 2025)
