class EscalationHandler:
    def __init__(self, max_attempts=3):
        self.max_attempts = max_attempts
        self.attempts = 0

    def record_failed_attempt(self):
        self.attempts += 1

    def should_escalate(self):
        return self.attempts >= self.max_attempts

    def display_escalation_message(self):
        print("\nEscalation Required")
        print("SupportBot could not identify the issue after 3 clarification attempts.")
        print("Please escalate this case to a human support agent.")