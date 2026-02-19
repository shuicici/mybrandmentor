import os
import datetime
import json

# Configuration
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STATE_DIRS = {
    "signals": os.path.join(BASE_DIR, "state/signals"),
    "hypotheses": os.path.join(BASE_DIR, "state/hypotheses"),
    "decisions": os.path.join(BASE_DIR, "state/decisions")
}
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

class Reporter:
    def __init__(self):
        self.today = datetime.datetime.now().strftime("%Y%m%d")

    def _get_files_from_today(self, directory):
        """Returns list of files created today in the given directory."""
        files = []
        if os.path.exists(directory):
            for f in os.listdir(directory):
                if f.endswith(".json") and self.today in f:
                    with open(os.path.join(directory, f), "r") as file:
                        files.append(json.load(file))
        return files

    def run(self):
        print(f"Reporter: Generating Daily Report for {self.today}...")
        
        signals = self._get_files_from_today(STATE_DIRS["signals"])
        hypotheses = self._get_files_from_today(STATE_DIRS["hypotheses"])
        decisions = self._get_files_from_today(STATE_DIRS["decisions"])

        report_content = f"""# Daily Work Report: {self.today}

## 1. Scouting Summary (Signals)
Total signals captured: {len(signals)}
"""
        for s in signals:
            report_content += f"- **[{s['source']}]** {s['observation']}\n"

        report_content += f"\n## 2. Operator Proposals (Hypotheses)\nTotal proposals generated: {len(hypotheses)}\n"
        for h in hypotheses:
            report_content += f"- **Ref: {h.get('signal_reference', 'N/A')}**\n  - *Proposal:* {h['proposal']}\n  - *Draft:* {h['draft']}\n"

        report_content += f"\n## 3. Steward Decisions\nTotal audits performed: {len(decisions)}\n"
        for d in decisions:
            status_emoji = "✅" if d['decision'] == "YES" else "❌"
            report_content += f"- {status_emoji} **Decision: {d['decision']}** (Ref: {d.get('hypothesis_reference', 'N/A')})\n  - *Rationale:* {d['rationale']}\n"

        os.makedirs(REPORTS_DIR, exist_ok=True)
        report_path = os.path.join(REPORTS_DIR, f"report_{self.today}.md")
        
        with open(report_path, "w") as f:
            f.write(report_content)
        
        print(f"Reporter: Daily Report generated at {report_path}")

if __name__ == "__main__":
    rep = Reporter()
    rep.run()
