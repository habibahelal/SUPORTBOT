
# SupportBot: Rule-Based Troubleshooting System

## 1. Project Overview

SupportBot is a rule-based expert system designed to diagnose customer support and technical issues using predefined IF-THEN rules. The system uses logical reasoning instead of machine learning to identify problems and provide solutions.

The system supports both forward chaining (diagnosing from symptoms) and backward chaining (verifying a suspected cause), along with explanation tracing and escalation handling.

---

## 2. Project Architecture

```

supportbot/
│
├── main.py
├── app.py
│
├── engine/
│   ├── inference_engine.py
│   ├── working_memory.py
│   ├── explanation.py
│   └── escalation.py
│
├── knowledge_base/
│   └── rules.json
│
├── tests/
│   └── test_cases.py
│
└── README.md

```

### Main Components

- `main.py`: Command-line interface for running the system
- `app.py`: Streamlit web interface for demonstration
- `inference_engine.py`: Implements forward and backward chaining
- `working_memory.py`: Stores user-provided facts
- `explanation.py`: Displays rule firing explanation
- `escalation.py`: Handles escalation logic
- `rules.json`: External knowledge base
- `test_cases.py`: Automated test validation

---

## 3. Knowledge Base

The knowledge base is stored in:

```

knowledge_base/rules.json

```

Each rule contains:

- Rule ID
- Domain
- Issue type
- Conditions
- Conclusion
- Severity
- Step-by-step solution

### Rule Distribution

```

NET  = 10 rules
HW   = 10 rules
SW   = 10 rules
MOB  = 10 rules
ECOM = 10 rules

Total = 50 rules

```

---

## 4. Reasoning Methods

### Forward Chaining

- User provides symptoms
- System matches conditions with rules
- First matching rule is triggered
- Diagnosis and solution are returned

Example:

```

router_on, router_led_red, restart_tried, isp_contract_active

```

---

### Backward Chaining

- User selects a suspected cause
- System verifies required conditions
- Confirms or rejects the hypothesis

---

## 5. Running the Project

### Run CLI Version

```

python main.py

```

---

### Run Streamlit Interface

Install Streamlit if needed:

```

pip install streamlit

```

Run the application:

```

streamlit run app.py

```

---

## 6. Running Test Cases

Run automated tests:

```

python -m tests.test_cases

```

### Test Cases

| Test Case | Scenario | Expected Output |
|----------|--------|----------------|
| TC-01 | No Internet | ISP outage or WAN port fault |
| TC-02 | Slow Wi-Fi | Wi-Fi channel congestion |
| TC-03 | Laptop Boot Failure | RAM or GPU fault |
| TC-04 | Payment Declined | Bank 3D Secure block |
| TC-05 | No Match | Escalation |

All test cases pass successfully.

---

## 7. Requirement Coverage

| Requirement | Implementation |
|------------|---------------|
| Rule-based system | Implemented using IF-THEN rules |
| 50+ rules | 50 rules implemented in JSON |
| 5 domains | NET, HW, SW, MOB, ECOM |
| Forward chaining | Implemented in inference engine |
| Backward chaining | Implemented in inference engine and UI |
| Step-by-step fix | Included in all rules |
| Severity classification | Critical, Major, Minor |
| Escalation | Triggered after failed attempts |
| Explanation trace | Displays rule reasoning |
| Test cases | Implemented and validated |

---

## 8. Conclusion

SupportBot successfully implements a complete rule-based troubleshooting system. It uses structured rules, logical reasoning, and modular design to simulate an expert support assistant.

The system is easy to extend and demonstrates key concepts of expert systems including inference, explanation, and decision support.
```


If something still looks weird after pasting, tell me what editor you’re using (VS Code, Notepad, etc.) and I’ll fix formatting for you instantly.
