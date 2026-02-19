import os
import datetime
import json
import re

# Configuration
SIGNALS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../state/signals"))
HYPOTHESES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../state/hypotheses"))
DECISIONS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../state/decisions"))
IDENTITY_CONTEXT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../context/page2video/core/identity.md"))

class Steward:
    def __init__(self):
        self.identity_context = self._load_identity_context()

    def _load_identity_context(self):
        if os.path.exists(IDENTITY_CONTEXT_PATH):
            with open(IDENTITY_CONTEXT_PATH, "r") as f:
                return f.read()
        return ""

    def _fact_check(self, draft, observation):
        """
        Phase 6: The Truth Gate.
        """
        hallucinations = []
        
        # Check for specific entities (Sora, Seedance, etc.)
        # Simplified check: every capitalized word in draft must be in observation or brand terms
        entities_in_draft = re.findall(r'[A-Z][a-zA-Z0-9]+', draft)
        
        brand_terms = ["Page2video", "Google", "OpenAI", "X", "One-click", "URL", "Video"]
        
        for entity in entities_in_draft:
            if entity in brand_terms:
                continue
            # If entity is in draft but not in signal observation
            if entity not in observation:
                 hallucinations.append(f"Unverified Entity: '{entity}'")
        
        return hallucinations

    def _audit_hypothesis(self, h_data):
        s_file = h_data.get("signal_file")
        if not s_file:
             return {"decision": "NO", "rationale": "Audit Error: Hypothesis has no signal reference."}

        s_path = os.path.join(SIGNALS_DIR, s_file)
        if not os.path.exists(s_path):
            return {"decision": "NO", "rationale": f"Audit Error: Original signal '{s_file}' missing."}

        with open(s_path, "r") as f:
            signal = json.load(f)

        observation = signal.get("observation", "")
        draft = h_data.get("draft", "")
        
        # 1. Truth Gate
        hallucinations = self._fact_check(draft, observation)
        
        # 2. Brand Audit
        audit_remarks = []
        if "一键操作" in draft or "快速" in draft:
            audit_remarks.append("Matches core differentiator: Speed & Ease of Use.")
        else:
            audit_remarks.append("Tone lacks specific brand keywords.")

        if hallucinations:
            return {
                "decision": "NO (HARD PROTECT)",
                "rationale": f"Grounding Failed. Unverified claims found: {', '.join(hallucinations)}",
                "grounding_status": "FAILED"
            }
        
        return {
            "decision": "YES",
            "rationale": f"Truth Gate PASSED. {'; '.join(audit_remarks)}",
            "grounding_status": "PASSED"
        }

    def run(self):
        print("Steward: Performing strict Fact-Check on hypotheses...")
        
        if not os.path.exists(HYPOTHESES_DIR):
             print("Steward: Hypotheses directory missing.")
             return

        hypotheses = [f for f in os.listdir(HYPOTHESES_DIR) if f.endswith(".json")]
        if not hypotheses:
            print("Steward: Nothing to audit.")
            return

        os.makedirs(DECISIONS_DIR, exist_ok=True)

        for h_file in hypotheses:
            with open(os.path.join(HYPOTHESES_DIR, h_file), "r") as f:
                try:
                    h_data = json.load(f)
                except json.JSONDecodeError:
                    continue

            print(f"Steward: Verifying Grounding for {h_file}...")
            audit = self._audit_hypothesis(h_data)
            
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"decision_{h_file.replace('.json', '')}_{timestamp}.json"
            filepath = os.path.join(DECISIONS_DIR, filename)

            with open(filepath, "w") as f:
                json.dump({
                    "timestamp": timestamp,
                    "hypothesis_reference": h_file,
                    **audit
                }, f, indent=2, ensure_ascii=False)

            print(f"Steward: Decision recorded -> {filename} [{audit['decision']}]")

if __name__ == "__main__":
    steward = Steward()
    steward.run()
