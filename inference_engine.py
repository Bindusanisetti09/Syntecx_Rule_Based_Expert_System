# ==========================================
# Forward Chaining Inference Engine
# ==========================================

class Rule:
    def __init__(self, conditions, conclusion):
        self.conditions = set(conditions)
        self.conclusion = conclusion


class ExpertSystem:

    def __init__(self):
        self.rules = []
        self.facts = set()
        self.log = []

    def add_rule(self, conditions, conclusion):
        self.rules.append(Rule(conditions, conclusion))

    def add_fact(self, fact):
        self.facts.add(fact.lower())

    def forward_chain(self):

        new_fact = True

        while new_fact:

            new_fact = False

            for rule in self.rules:

                if rule.conditions.issubset(self.facts):

                    if rule.conclusion not in self.facts:

                        self.facts.add(rule.conclusion)

                        self.log.append({
                            "rule": list(rule.conditions),
                            "result": rule.conclusion
                        })

                        new_fact = True

    def get_results(self):

        diseases = []

        for fact in self.facts:

            if fact.startswith("DISEASE:"):
                diseases.append(fact.replace("DISEASE:", ""))

        return diseases

    def print_reasoning(self):

        print("\n========== Reasoning Path ==========\n")

        if len(self.log) == 0:
            print("No rule fired.")
            return

        count = 1

        for item in self.log:

            print(f"Step {count}")

            print("IF")

            for condition in item["rule"]:
                print("  -", condition)

            print("THEN")

            print("  ->", item["result"])

            print()

            count += 1