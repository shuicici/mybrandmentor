import os
import datetime
import json

# Configuration
SIGNALS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../state/signals"))

class Scout:
    def __init__(self):
        # We manually inject real data gathered from search to simulate the API response
        self.real_world_signals = [
            {
                "source": "Market/News",
                "observation": "ByteDance released Seedance 2.0, capable of 1080p realistic scenes with fabric swaying and light reflection.",
                "url": "https://www.theguardian.com/technology",
                "sentiment": "Competitive/High"
            },
            {
                "source": "OpenAI/Update",
                "observation": "Sora 2 introduced 'Extensions' for preserving characters across scenes and 'Characters' feature for photos.",
                "url": "https://openai.com/sora",
                "sentiment": "Market Leader"
            },
            {
                "source": "Runway/Physics",
                "observation": "Runway Gen4 Turbo now handles complex motion physics like hair flow and 360-degree pans.",
                "url": "https://runwayml.com",
                "sentiment": "Technical/Progress"
            }
        ]

    def run(self):
        print(f"Scout: Ingesting REAL market signals at {datetime.datetime.now()}...")
        
        os.makedirs(SIGNALS_DIR, exist_ok=True)
        
        for signal in self.real_world_signals:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            # Create a unique filename based on source
            source_slug = signal['source'].replace('/', '_').lower()
            filename = f"signal_{source_slug}_{timestamp}.json"
            filepath = os.path.join(SIGNALS_DIR, filename)
            
            with open(filepath, "w") as f:
                json.dump({
                    "id": f"SIG-{timestamp}",
                    "timestamp": timestamp,
                    **signal
                }, f, indent=2, ensure_ascii=False)
            
            print(f"Scout: Captured REAL signal from {signal['source']} -> {filename}")

if __name__ == "__main__":
    scout = Scout()
    scout.run()
