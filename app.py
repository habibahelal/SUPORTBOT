import json
import streamlit as st

from engine.working_memory import WorkingMemory
from engine.inference_engine import InferenceEngine
from engine.explanation import ExplanationModule


def load_rules():
    with open("knowledge_base/rules.json", "r") as file:
        return json.load(file)


def parse_facts(text):
    return [fact.strip() for fact in text.split(",") if fact.strip()]


def print_result(diagnosis, explanation):
    st.success("✅ Diagnosis Found")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rule Fired", diagnosis["id"])

    with col2:
        st.metric("Severity", diagnosis["severity"])

    with col3:
        st.metric("Issue Type", diagnosis["issue_type"])

    st.markdown("### 🧠 Root Cause")
    st.info(diagnosis["conclusion"])

    st.markdown("### 🛠️ Step-by-Step Fix")
    for i, step in enumerate(diagnosis["solution_steps"], start=1):
        st.write(f"**{i}.** {step}")

    st.markdown("### 📌 Explanation Trace")
    for item in explanation.trace:
        st.code(
            f"Rule Fired: {item['rule_id']}\n"
            f"Matched Conditions: {', '.join(item['conditions'])}\n"
            f"Conclusion: {item['conclusion']}"
        )


def run_forward_chaining(facts):
    rules = load_rules()
    memory = WorkingMemory()
    explanation = ExplanationModule()

    memory.add_facts(facts)
    engine = InferenceEngine(rules, memory, explanation)
    diagnosis = engine.forward_chain()

    return diagnosis, explanation


def run_backward_chaining(selected_rule, answers):
    rules = load_rules()
    memory = WorkingMemory()
    explanation = ExplanationModule()

    for condition, answer in answers.items():
        if answer == "Yes":
            memory.add_fact(condition)

    engine = InferenceEngine(rules, memory, explanation)

    if all(answer == "Yes" for answer in answers.values()):
        diagnosis = selected_rule
        explanation.add_fired_rule(selected_rule)
        return diagnosis, explanation

    return None, explanation


st.set_page_config(
    page_title="SupportBot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 SupportBot")
st.markdown("### Rule-Based Troubleshooting Expert System")
st.caption("Forward Chaining • Backward Chaining • Explanation Trace • Escalation • External JSON Knowledge Base")

rules = load_rules()

with st.sidebar:
    st.header("📚 Knowledge Base")
    st.success(f"Total Rules: {len(rules)}")

    st.markdown("""
    **Rule Distribution**
    - NET = 10
    - HW = 10
    - SW = 10
    - MOB = 10
    - ECOM = 10

    **Total = 50 rules**
    """)

    st.divider()

    st.header("🎬 Demo Inputs")
    st.code("router_on, router_led_red, restart_tried, isp_contract_active")
    st.code("weak_signal, many_devices_connected, using_2_4ghz")
    st.code("black_screen, power_led_on, fans_spin, no_post_beep")
    st.code("card_valid, balance_ok, secure_3d_failed")
    st.code("nothing_works")

st.divider()

mode = st.radio(
    "Choose reasoning mode:",
    ["Forward Chaining: Diagnose from symptoms", "Backward Chaining: Verify suspected cause"],
    horizontal=True
)

st.divider()

if mode == "Forward Chaining: Diagnose from symptoms":
    st.markdown("## 🧑‍💻 Customer Issue Report")

    user_input = st.text_area(
        "Type customer symptoms/facts:",
        placeholder="Example: router_on, router_led_red, restart_tried, isp_contract_active",
        height=100
    )

    if st.button("🔍 Diagnose Issue", use_container_width=True):
        facts = parse_facts(user_input)

        if not facts:
            st.warning("Please enter at least one symptom.")
        else:
            with st.chat_message("user"):
                st.write(user_input)

            with st.chat_message("assistant"):
                st.write("Analyzing symptoms using forward chaining...")

            diagnosis, explanation = run_forward_chaining(facts)

            st.divider()

            if diagnosis:
                print_result(diagnosis, explanation)
            else:
                st.error("❌ No matching rule found.")

                st.markdown("### 🚨 Escalation Simulation")
                st.write("Clarification attempt 1/3: No matching facts found.")
                st.write("Clarification attempt 2/3: Symptoms still unclear.")
                st.write("Clarification attempt 3/3: No diagnosis reached.")

                st.warning("Escalation Required: Please transfer this case to a human support agent.")

else:
    st.markdown("## 🔎 Suspected Cause Verification")

    conclusions = [rule["conclusion"] for rule in rules]
    selected_conclusion = st.selectbox(
        "Select suspected cause:",
        conclusions
    )

    selected_rule = next(
        rule for rule in rules if rule["conclusion"] == selected_conclusion
    )

    st.info(f"SupportBot will verify: **{selected_rule['conclusion']}**")

    st.markdown("### Answer verification questions")

    answers = {}

    for condition in selected_rule["conditions"]:
        answers[condition] = st.radio(
            f"Is this true? `{condition}`",
            ["Yes", "No"],
            horizontal=True,
            key=condition
        )

    if st.button("✅ Verify Suspected Cause", use_container_width=True):
        diagnosis, explanation = run_backward_chaining(selected_rule, answers)

        st.divider()

        if diagnosis:
            st.success("✅ Suspected cause verified using backward chaining.")
            print_result(diagnosis, explanation)
        else:
            st.error("❌ Suspected cause could not be verified.")
            st.warning("At least one required condition was rejected, so the suspected conclusion is not confirmed.")

st.divider()
st.caption("SupportBot | Rule-Based Expert System | No Machine Learning Used")