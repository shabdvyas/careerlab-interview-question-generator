import random

BANK = {
    "ai-engineer": {
        "technical": [
            ("easy", "Explain the bias-variance tradeoff with an example."),
            ("easy", "What is the difference between supervised and unsupervised learning?"),
            ("medium", "How would you handle a highly imbalanced training dataset?"),
            ("medium", "Walk through how you would evaluate a classification model in production."),
            ("hard", "Design a feature store serving both batch and real-time inference."),
            ("hard", "How do you detect and respond to data drift in a deployed model?"),
        ],
        "behavioural": [
            ("easy", "Tell me about a project you are proud of."),
            ("medium", "Describe a time a model you built failed. What did you learn?"),
            ("hard", "Tell me about a disagreement with a stakeholder over a deadline."),
        ],
        "system-design": [
            ("medium", "Design a recommendation system for a video platform."),
            ("hard", "Design an LLM-powered support chatbot handling 10k requests/day."),
        ],
    },
    "web-developer": {
        "technical": [
            ("easy", "What happens when you type a URL into a browser?"),
            ("medium", "Explain REST vs GraphQL tradeoffs."),
            ("hard", "How would you debug a memory leak in a long-running Node service?"),
        ],
        "behavioural": [
            ("easy", "How do you prioritise when everything is urgent?"),
            ("medium", "Describe shipping a feature under a tight deadline."),
        ],
        "system-design": [
            ("medium", "Design a URL shortener."),
            ("hard", "Design a real-time collaborative document editor."),
        ],
    },
}
STAR = "Answer with STAR: Situation -> Task -> Action -> Result (quantify the result)."

def generate(role, count=6, difficulty=None, seed=42):
    rng = random.Random(seed)
    pool = []
    for category, questions in BANK.get(role, {}).items():
        for level, text in questions:
            if difficulty is None or level == difficulty:
                pool.append((category, level, text))
    rng.shuffle(pool)
    return pool[:count]

def rubric():
    return {"Clarity": 25, "Depth of knowledge": 25, "Examples / evidence": 25,
            "Communication": 15, "Questions for interviewer": 10}

def main():
    print("=== Interview Question Generator ===")
    for role in BANK:
        print(f"\nRole: {role}  (practice set of 5)")
        for i, (cat, level, text) in enumerate(generate(role, 5, seed=7), 1):
            print(f"  {i}. [{cat} | {level}] {text}")
            if cat == "behavioural":
                print(f"     {STAR}")
    print("\nHard-only AI Engineer questions:")
    for cat, level, text in generate("ai-engineer", 10, difficulty="hard", seed=1):
        print(f"  - [{cat}] {text}")
    print("\nSelf-scoring rubric (100 pts):")
    for k, v in rubric().items():
        print(f"  {k:<24} {v} pts")

if __name__ == "__main__":
    main()
