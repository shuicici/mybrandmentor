# Skills

> Universal brand stewardship expertise that protects your voice, guards your aesthetic, and guides your story.

---

## What Skills Are

Skills are structured prompts that give AI tools specific domain expertise. In **MyBrandMentor**, skills define the methodology for brand protection, persona-aligned creation, and narrative growth.

**Key principle:** Skills are universal. The same skill works with any AI tool. Context files in `../context/` make the output specific to your unique brand DNA.

### Anatomy of a Skill

Each skill consists of these files:

| Component | What It Does | Location |
|-----------|-------------|----------|
| **Manifest** | Lists every file this skill needs | `[skill-name]/manifest.yaml` |
| **Skill File** | Methodology, workflow, quality checks | `[skill-name]/[skill-name]-skill.md` |
| **References** | Domain-specific guidelines and templates | `[skill-name]/references/` |

---

## Core Brand Skills

These 7 skills form the heart of the MyBrandMentor system.

| Skill | Purpose | Role |
|-------|---------|------|
| [Brand Stewardship](brand-stewardship/guardrail-skill.md) | Consistency audits, voice protection, drift detection | The Protector |
| [Brand Drafting](brand-drafting/brand-drafting-skill.md) | Persona-aligned content production (Safe, Sharp, Minimalist) | The Guide |
| [Visual Guardrail](visual-guardrail/visual-guardrail-skill.md) | Aesthetic DNA verification and visual consistency audit | The Auditor |
| [Brand Visual Generation](brand-visual-generation/brand-visual-generation-skill.md) | AI image generation aligned with brand visual rules | The Artist |
| [Narrative Extension](narrative-extension/narrative-extension-skill.md) | Developing brand stories and lore over time | The Historian |
| [Brand Ops Rhythm](brand-ops-rhythm/brand-ops-rhythm-skill.md) | Managing brand workflows, schedules, and consistency cycles | The Operator |
| [Brand Outreach Discovery](brand-outreach-discovery/brand-outreach-discovery-skill.md) | Channel-specific strategy and message-market fit research | The Scout |

---

## How to Use a Skill

### AI Coding Tools (Claude Code, Cursor, Windsurf, etc.)

Just state the task (e.g., "audit this post for brand drift"). These tools auto-read `AGENTS.md`, which coordinates the necessary skills and contexts automatically.

### Chat Tools (ChatGPT, Gemini, etc.)

Check the `manifest.yaml` in the skill's directory for the list of dependencies, then load them:

1. **Load the skill file** — from `always_load` in the manifest.
2. **Load your context** — from `context/` (Your Identity, Voice, Core DNA).
3. **Execute** — The skill will guide you through the process.

---

## Related

- [Frameworks](../frameworks/_README.md) — Methodologies referenced by skills
- [System Overview](../README.md) — How the MyBrandMentor System works
