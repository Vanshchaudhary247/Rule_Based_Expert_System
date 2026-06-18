from rules import rules


class RuleEngine:

    def __init__(self, facts, logger):
        self.facts = set(facts)
        self.logger = logger

    def forward_chaining(self):

        changed = True

        while changed:

            changed = False

            for rule in rules:

                conditions = rule["if"]
                conclusion = rule["then"]

                if (
                    all(condition in self.facts for condition in conditions)
                    and conclusion not in self.facts
                ):

                    self.facts.add(conclusion)

                    self.logger.add_log(
                        f"{conditions} => {conclusion}"
                    )

                    changed = True

        return self.facts