# SupportBot: Rule-Based Troubleshooting System## 1. Project OverviewSupportBot is a rule-based expert system for automated customer support and product troubleshooting. The system diagnoses user-reported issues using handcrafted IF-THEN rules stored in an external JSON knowledge base.The project does not use machine learning or neural networks. All diagnoses are produced through symbolic reasoning using a structured inference engine.---## 2. Project Architecture```textsupportbot/│├── main.py├── app.py│├── engine/│   ├── inference_engine.py│   ├── working_memory.py│   ├── explanation.py│   └── escalation.py│├── knowledge_base/│   └── rules.json│├── tests/│   └── test_cases.py│└── README.md
Main Components


main.py: Command-line interface for running the system.


app.py: Streamlit web interface for a visual demo.


engine/inference_engine.py: Implements forward chaining and backward chaining.


engine/working_memory.py: Stores user-provided facts during a session.


engine/explanation.py: Displays the fired rule trace and reasoning explanation.


engine/escalation.py: Handles escalation after failed clarification attempts.


knowledge_base/rules.json: External knowledge base containing the IF-THEN rules.


tests/test_cases.py: Automated test cases for validating required scenarios.



3. Knowledge Base
The knowledge base is stored externally in:
knowledge_base/rules.json
Each rule contains:


Rule ID


Domain


Issue type


Conditions


Conclusion


Severity


Step-by-step solution


Example rule structure:
{  "id": "NET-001",  "domain": "Internet & Networking",  "issue_type": "No Internet",  "conditions": ["router_on", "router_led_red", "restart_tried", "isp_contract_active"],  "conclusion": "ISP outage or WAN port fault",  "severity": "Critical",  "solution_steps": [    "Check all devices.",    "Check WAN cable.",    "Restart router.",    "Contact ISP."  ]}
Rule Distribution
The system contains 50 IF-THEN rules distributed across 5 domains:
NET  = 10 rulesHW   = 10 rulesSW   = 10 rulesMOB  = 10 rulesECOM = 10 rulesTotal = 50 rules

4. Reasoning Methods
Forward Chaining
Forward chaining is used when the user provides symptoms or facts. The system checks these facts against the knowledge base and fires the first rule whose conditions are fully satisfied.
Example input:
router_on, router_led_red, restart_tried, isp_contract_active
Expected diagnosis:
ISP outage or WAN port fault
Backward Chaining
Backward chaining is used when the user wants to verify a suspected cause. The system checks the conditions required for that conclusion by asking targeted yes/no questions.
Example suspected cause:
ISP outage or WAN port fault
The system verifies whether the required conditions are true.

5. Running the Project
Run the CLI Version
From the project root folder:
python main.py
The CLI version allows the user to:


Diagnose an issue from symptoms


Verify a suspected cause


View the fired rule explanation trace


Trigger escalation if no rule matches after clarification attempts



Run the Streamlit Web Interface
Install Streamlit if needed:
pip install streamlit
Run the app:
streamlit run app.py
The Streamlit interface provides a visual demo of:


Forward chaining diagnosis


Backward chaining verification


Rule fired


Severity classification


Step-by-step fix


Explanation trace


Escalation message for unmatched cases



6. Running the Test Cases
The project includes automated tests for the required scenarios.
Run:
python -m tests.test_cases
The test file validates:
Test CaseScenarioExpected OutputTC-01No InternetISP outage or WAN port faultTC-02Slow Wi-FiWi-Fi channel congestionTC-03Laptop Boot FailureRAM or GPU faultTC-04Payment DeclinedBank 3D Secure blockTC-05No Match / EscalationEscalation
All test cases are expected to pass.

7. Requirement Coverage
RequirementImplementationIssue input via CLI or UIImplemented in main.py and app.py50+ IF-THEN rulesImplemented in rules.json with 50 structured rules5+ product categoriesCovered: NET, HW, SW, MOB, ECOMForward chainingImplemented in InferenceEngine.forward_chain()Backward chainingImplemented in InferenceEngine.backward_chain() and demonstrated in UIStep-by-step fixIncluded in every rule under solution_stepsSeverity classificationIncluded in every rule as Critical, Major, or MinorEscalationImplemented through EscalationHandler after 3 failed attemptsExplanation traceImplemented through ExplanationModuleDemo test casesImplemented in tests/test_cases.py

8. Conclusion
SupportBot satisfies the required rule-based troubleshooting system specifications. It uses an external knowledge base, working memory, forward chaining, backward chaining, explanation tracing, severity classification, escalation handling, and automated test validation.
The system is modular, easy to extend, and demonstrates the core behavior of a rule-based expert system for customer support.
