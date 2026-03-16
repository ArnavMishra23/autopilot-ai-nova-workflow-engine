import time

def execute_plan(plan):

    results = []

    for step in plan:

        if "data" in step.lower():
            action = "🔗 Data Agent connecting to data sources..."
        elif "report" in step.lower():
            action = "📊 Report Agent generating analytics..."
        elif "email" in step.lower() or "distribute" in step.lower():
            action = "📧 Notification Agent sending report..."
        else:
            action = "⚙️ Workflow Agent processing step..."

        results.append(f"{action} ({step})")

        time.sleep(0.5)

    return results