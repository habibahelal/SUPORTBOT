class ExplanationModule:
    def __init__(self):
        self.trace = []

    def add_fired_rule(self, rule):
        self.trace.append({
            "rule_id": rule["id"],
            "conditions": rule["conditions"],
            "conclusion": rule["conclusion"]
        })

    def display_trace(self):
        if not self.trace:
            print("No rules were fired.")
            return

        print("\nExplanation Trace:")
        for item in self.trace:
            print(f"- Rule {item['rule_id']} fired")
            print(f"  Because conditions matched: {', '.join(item['conditions'])}")
            print(f"  Therefore concluded: {item['conclusion']}")