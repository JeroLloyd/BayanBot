import json
import random

# We simulate 3 distinct personas for academic rigor
PERSONAS = {
    "formal": "English-speaking professional, polite, complete sentences.",
    "vernacular": "Tagalog/Taglish speaker, conversational, uses 'po' and 'opo'.",
    "sms": "Short, keyword-heavy, typos, jejemon-style, urgent."
}

# The ground truth mapping (Intent -> Query)
INTENT_PATTERNS = {
    "clearance_reqs": [
        ("What are the requirements for a clearance?", "formal"),
        ("ano po kailangan para sa clearance?", "vernacular"),
        ("reqs 4 clearance", "sms"),
        ("how get brgy clearance for work", "formal"),
        ("magkano bayad sa clearance?", "vernacular")
    ],
    "health_sched": [
        ("Is the doctor available today?", "formal"),
        ("may doktor ba ngayon?", "vernacular"),
        ("sched ng checkup", "sms"),
        ("what time is the vaccination drive?", "formal"),
        ("kailan bakuna ni baby", "vernacular")
    ],
    "complaint": [
        ("I want to file a noise complaint.", "formal"),
        ("reklamo ko kapitbahay ko ang ingay", "vernacular"),
        ("pa blotter po away", "sms"),
        ("how to file case in lupon", "formal")
    ]
}

def generate_test_set():
    dataset = []
    
    for intent, queries in INTENT_PATTERNS.items():
        for query_text, style in queries:
            dataset.append({
                "query": query_text,
                "intent": intent,
                "style": style,
                "expected_retrieval_topic": intent.split('_')[0] # simplistic mapping
            })
            
    # Save as JSONL (Standard for finetuning/evals)
    with open("data/synthetic_logs/user_queries.jsonl", "w", encoding="utf-8") as f:
        for entry in dataset:
            f.write(json.dumps(entry) + "\n")
            
    print(f"[SUCCESS] Generated {len(dataset)} synthetic user queries.")

if __name__ == "__main__":
    generate_test_set()