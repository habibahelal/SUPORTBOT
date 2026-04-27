import json
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from engine.working_memory import WorkingMemory
from engine.inference_engine import InferenceEngine
from engine.explanation import ExplanationModule


def load_rules():
    with open("knowledge_base/rules.json", "r") as file:
        return json.load(file)


def run_test(test_name, facts, expected):
    rules = load_rules()
    memory = WorkingMemory()
    explanation = ExplanationModule()

    memory.add_facts(facts)
    engine = InferenceEngine(rules, memory, explanation)

    diagnosis = engine.forward_chain()

    print("=" * 50)
    print(f"Running {test_name}")
    print(f"Input: {facts}")

    if diagnosis:
        print(f"Output: {diagnosis['conclusion']}")
        print(f"Expected: {expected}")

        if diagnosis["conclusion"] == expected:
            print("✅ PASS")
        else:
            print("❌ FAIL")
    else:
        print("Output: No diagnosis")
        print(f"Expected: {expected}")

        if expected == "Escalation":
            print("✅ PASS")
        else:
            print("❌ FAIL")


if __name__ == "__main__":
    run_test(
        "TC-01 No Internet",
        ["router_on", "router_led_red", "restart_tried", "isp_contract_active"],
        "ISP outage or WAN port fault"
    )

    run_test(
        "TC-02 Slow Wi-Fi",
        ["weak_signal", "many_devices_connected", "using_2_4ghz"],
        "Wi-Fi channel congestion"
    )

    run_test(
        "TC-03 Laptop Boot Failure",
        ["black_screen", "power_led_on", "fans_spin", "no_post_beep"],
        "RAM or GPU fault"
    )

    run_test(
        "TC-04 Payment Declined",
        ["card_valid", "balance_ok", "secure_3d_failed"],
        "Bank 3D Secure block"
    )

    run_test(
        "TC-05 Escalation",
        ["nothing_works"],
        "Escalation"
    )