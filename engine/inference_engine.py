class InferenceEngine:
    def __init__(self, rules, working_memory, explanation_module=None):
        self.rules = rules
        self.working_memory = working_memory
        self.explanation_module = explanation_module
        self.fired_rules = []

    def forward_chain(self):
        for rule in self.rules:
            if self._rule_matches(rule):
                self.fired_rules.append(rule["id"])

                if self.explanation_module:
                    self.explanation_module.add_fired_rule(rule)

                return rule

        return None

    def backward_chain(self, suspected_conclusion):
        for rule in self.rules:
            if rule["conclusion"].lower() == suspected_conclusion.lower():
                print(f"\nVerifying suspected cause: {rule['conclusion']}")
                print("-" * 50)

                for condition in rule["conditions"]:
                    if not self.working_memory.has_fact(condition):
                        answer = input(f"Is this true? {condition} (yes/no): ").strip().lower()

                        if answer in ["yes", "y"]:
                            self.working_memory.add_fact(condition)
                        else:
                            print("\nSuspected cause could not be verified.")
                            return None

                self.fired_rules.append(rule["id"])

                if self.explanation_module:
                    self.explanation_module.add_fired_rule(rule)

                return rule

        print("\nNo rule found for this suspected cause.")
        return None

    def _rule_matches(self, rule):
        for condition in rule["conditions"]:
            if not self.working_memory.has_fact(condition):
                return False
        return True