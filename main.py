import json

from engine.working_memory import WorkingMemory
from engine.inference_engine import InferenceEngine
from engine.explanation import ExplanationModule
from engine.escalation import EscalationHandler


def load_rules(file_path):
    with open(file_path, "r") as file:
        return json.load(file)


def print_diagnosis(diagnosis, explanation):
    print("\nDiagnosis Found")
    print("-" * 50)
    print(f"Rule Fired: {diagnosis['id']}")
    print(f"Domain: {diagnosis['domain']}")
    print(f"Issue Type: {diagnosis['issue_type']}")
    print(f"Root Cause: {diagnosis['conclusion']}")
    print(f"Severity: {diagnosis['severity']}")

    print("\nStep-by-Step Fix:")
    for i, step in enumerate(diagnosis["solution_steps"], start=1):
        print(f"{i}. {step}")

    explanation.display_trace()


def collect_facts(memory):
    print("\nEnter the symptoms/facts you know.")
    print("Example: router_on, router_led_red, restart_tried, isp_contract_active")
    print("Separate each fact with a comma.\n")

    user_input = input("Symptoms: ")
    facts = [fact.strip() for fact in user_input.split(",") if fact.strip()]
    memory.add_facts(facts)


def diagnose_from_symptoms(engine, memory, explanation, escalation):
    collect_facts(memory)
    diagnosis = engine.forward_chain()

    print("\n" + "-" * 50)

    if diagnosis:
        print_diagnosis(diagnosis, explanation)
    else:
        print("No diagnosis found yet.")

        while not diagnosis and not escalation.should_escalate():
            escalation.record_failed_attempt()

            print(f"\nClarification attempt {escalation.attempts}/3")
            extra_input = input("Please enter more symptoms/facts: ")

            extra_facts = [fact.strip() for fact in extra_input.split(",") if fact.strip()]
            memory.add_facts(extra_facts)

            diagnosis = engine.forward_chain()

            if diagnosis:
                print_diagnosis(diagnosis, explanation)
                break

        if not diagnosis:
            escalation.display_escalation_message()


def verify_suspected_cause(engine, explanation):
    suspected = input("\nEnter suspected cause exactly or close to rule conclusion: ")
    diagnosis = engine.backward_chain(suspected)

    if diagnosis:
        print_diagnosis(diagnosis, explanation)


def main():
    print("=" * 50)
    print("SupportBot — Rule-Based Troubleshooting System")
    print("=" * 50)

    rules = load_rules("knowledge_base/rules.json")
    memory = WorkingMemory()
    explanation = ExplanationModule()
    escalation = EscalationHandler()
    engine = InferenceEngine(rules, memory, explanation)

    print("\nChoose mode:")
    print("1. Diagnose issue from symptoms")
    print("2. Verify a suspected cause")

    choice = input("\nEnter choice 1 or 2: ").strip()

    if choice == "1":
        diagnose_from_symptoms(engine, memory, explanation, escalation)
    elif choice == "2":
        verify_suspected_cause(engine, explanation)
    else:
        print("Invalid choice. Please run the program again and choose 1 or 2.")

    print("-" * 50)


if __name__ == "__main__":
    main()