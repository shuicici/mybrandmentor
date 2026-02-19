import os
import datetime
import json

# Configuration
SIGNALS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../state/signals"))
HYPOTHESES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../state/hypotheses"))
VOICE_CONTEXT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../context/page2video/core/voice.md"))

class Operator:
    def __init__(self):
        self.voice_rules = self._load_voice_context()

    def _load_voice_context(self):
        if os.path.exists(VOICE_CONTEXT_PATH):
            with open(VOICE_CONTEXT_PATH, "r") as f:
                return f.read()
        return ""

    def _generate_hypothesis(self, signal):
        observation = signal.get("observation", "")
        
        # Simulating LLM draft based on real signal
        if "Seedance 2.0" in observation:
            draft = "竞品 Seedance 2.0 发布了？没关系，page2video 依然坚持‘一键操作’，让复杂的 1080p 视频瞬间生成，这才是真正的效率。"
        elif "Sora 2" in observation:
            draft = "发现 Sora 2 的新动向了吗？在它追求电影感的同时，page2video 依然专注于让你用最短的时间，粘贴链接即出视频。一键变现，高效直接。"
        else:
            draft = f"市场有新动态：{observation}。page2video 致力于化繁为简，让一切快速生成。"

        return {
            "proposal": f"Respond to {signal.get('source')} update.",
            "draft": draft,
            "evidence_reference": signal.get("id", "N/A")
        }

    def run(self):
        print("Operator: Scanning for REAL signals...")
        
        signals = [f for f in os.listdir(SIGNALS_DIR) if f.endswith(".json")]
        if not signals:
            print("Operator: No signals found.")
            return

        os.makedirs(HYPOTHESES_DIR, exist_ok=True)

        for s_file in signals:
            with open(os.path.join(SIGNALS_DIR, s_file), "r") as f:
                signal_data = json.load(f)

            print(f"Operator: Processing {signal_data.get('id')}...")
            hypothesis = self._generate_hypothesis(signal_data)
            
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"hypothesis_{s_file.replace('.json', '')}.json"
            filepath = os.path.join(HYPOTHESES_DIR, filename)

            with open(filepath, "w") as f:
                json.dump({
                    "timestamp": timestamp,
                    "signal_file": s_file,
                    **hypothesis
                }, f, indent=2, ensure_ascii=False)
            
            print(f"Operator: Hypothesis generated -> {filename}")

if __name__ == "__main__":
    op = Operator()
    op.run()
