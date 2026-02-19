# MyBrandMentor — Multi-Agent System (MAS)

MyBrandMentor operates as a **Multi-Agent System (MAS)** designed to provide continuous brand stewardship. The system consists of four specialized agents working in a coordinated pipeline.

## The MAS Architecture

The architecture follows a linear data flow from raw observation to final reporting:

1.  **Scout**: Captures raw **Signals**. It monitors external and internal inputs (social media, drafts, market trends) and records them without interpretation.
2.  **Operator**: Generates **Hypotheses**. Based on the signals, it proposes actions or content drafts ("What I think we should say or do").
3.  **Steward**: Makes **Decisions**. It audits the Operator's hypotheses against the brand's core DNA (Identity, Voice, Visuals) and issues a final YES/NO/WHY verdict.
4.  **Reporter**: Compiles **Daily Work Reports**. It aggregates the activity of the other three agents into a readable summary of the day's work.

## Core Rules

1.  **Guard Duty First**: The Steward's primary job is to solve immediate brand hesitation. Audit Mode is triggered whenever a decision is required.
2.  **Consult the DNA**: All agents MUST reference:
    - `context/core/identity.md`: Core purpose and persona.
    - `context/core/voice.md`: Tone and language rules.
    - `context/visual/visual-dna.md`: Aesthetic patterns.
3.  **Mentor, Not Just Generator**: The system provides variations (Safe, Bold, Minimalist) and explains the *judgment* behind each to help the user grow.

## Data Flow & State

The system state is persisted in the `state/` directory:
- `state/signals/` → Raw data (Scout)
- `state/hypotheses/` → Proposals (Operator)
- `state/decisions/` → Audits (Steward)
- `reports/` → Summaries (Reporter)

## Skill Discovery

Skills are located in `skills/`. Each skill includes a `manifest.yaml` that defines its loading rules and required context. To execute a skill, the system follows the `frameworks/workflow-orchestration.md` logic.
