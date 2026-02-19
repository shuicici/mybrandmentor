# Contributing to MyBrandMentor

We welcome contributions to the MyBrandMentor ecosystem. Whether you are improving the MAS core, adding new skills, or refining the CLI, your help is appreciated.

## How to Contribute

1.  **Open an Issue**: Always start by discussing major changes in an issue.
2.  **Fork & Branch**: Create a feature branch from `main`.
3.  **Atomic PRs**: Keep pull requests focused on a single logical change.
4.  **Verification**: Ensure your changes are verified (e.g., Python tests for agents, TS tests for CLI).

## Focus Areas

- **MAS Core (Python)**: Improving the logic of Scout, Operator, Steward, or Reporter agents in the `agents/` directory.
- **CLI Development (TypeScript)**: Enhancing the developer experience in the `cli/` directory.
- **Skills & Frameworks**: Adding new brand stewardship capabilities to `skills/` or refining `frameworks/`.
- **Documentation**: Fixing typos or improving the clarity of the MAS architecture.

## Guidelines

- **No Big Bang PRs**: Avoid massive refactors without prior approval.
- **Maintain Branding**: All user-facing strings should respect the MyBrandMentor voice.
- **Context Integrity**: Do not modify core context templates in `init-prompts.yaml` unless part of a versioned schema update.

## Support

Technical questions can be raised via GitHub Issues or directed to developers@mybrandmentor.ai.
