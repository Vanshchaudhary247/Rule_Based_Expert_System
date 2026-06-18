from rule_engine import RuleEngine
from logger import Logger

def main():

    symptoms = input(
        "Enter symptoms separated by comma: "
    )

    facts = [
        symptom.strip().lower()
        for symptom in symptoms.split(",")
    ]

    logger = Logger()

    engine = RuleEngine(
        facts,
        logger
    )

    final_facts = (
        engine.forward_chaining()
    )

    print("\nFinal Conclusions:")

    for fact in final_facts:
        print("-", fact)

    logger.show_logs()


if __name__ == "__main__":
    main()