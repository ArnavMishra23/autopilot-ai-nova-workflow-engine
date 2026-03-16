def create_plan(goal: str):
    """
    Simulates enterprise planning agent.
    Later this will call Amazon Nova Lite.
    """

    if not goal:
        return ["No goal provided"]

    # Fake intelligent planning (for now)
    plan = [
        f"Analyze enterprise goal: {goal}",
        "Break goal into workflow tasks",
        "Identify tools needed (Email, Docs, CRM)",
        "Execute automation steps",
        "Validate results using multimodal checks"
    ]

    return plan