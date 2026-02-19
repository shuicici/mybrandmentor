# State Directory

This directory manages the data flow between the MAS agents (Scout, Operator, Steward).

## Structure

- **[signals/](signals/)**: Raw observations from the Scout (no interpretation).
- **[hypotheses/](hypotheses/)**: Proposals from the Operator based on signals ("What I think we should say").
- **[decisions/](decisions/)**: Final verdicts from the Steward (YES / NO / WHY).
