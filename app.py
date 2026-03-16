import streamlit as st
from agents.executor import execute_plan
from agents.validator import validate_results
import time
import boto3
import json

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

def generate_workflow(goal):

    prompt = f"""
You are an enterprise workflow planner.

Break this goal into workflow steps.

Goal: {goal}

Return ONLY a numbered list of workflow steps.

Example format:

1. Step name
2. Step name
3. Step name

Do not include headings, markdown, or explanations.
"""

    request_body = {
        "messages": [
            {
                "role": "user",
                "content": [{"text": prompt}],
            }
        ],
        "inferenceConfig": {
            "maxTokens": 512,
            "temperature": 0.3
        }
    }

    try:
        response = bedrock.invoke_model(
        modelId="us.amazon.nova-2-lite-v1:0",
        body=json.dumps(request_body)
        )

        response_body = json.loads(response["body"].read())

    except Exception:
        return "1. AWS credentials expired. Please refresh the AWS session."


    content_list = response_body["output"]["message"]["content"]

    output_text = ""

    for content in content_list:
        if "text" in content:
            output_text += content["text"]

    if output_text.strip() == "":
        return "1. Unable to generate workflow steps."

    return output_text


st.set_page_config(page_title="AutoPilot AI", layout="wide")

st.title("🚀 AutoPilot AI — Enterprise Workflow Engine")
st.caption("Powered by Amazon Nova 2 Lite via Amazon Bedrock")

st.sidebar.title("Model Info")
st.sidebar.success("Model: Amazon Nova 2 Lite")
st.sidebar.write("Provider: Amazon Bedrock")
st.sidebar.write("Mode: Agentic Workflow Planning")

st.subheader("🧠 AI Workflow Architecture")
st.graphviz_chart("""
digraph {
    rankdir=LR;
    
    Goal [shape=oval, style=filled, color=lightblue];
    Planner [label="Nova Planner Agent", shape=box, style=filled, color=lightgreen];
    Executor [label="Executor Agents", shape=box, style=filled, color=orange];
    Validator [label="Validator Agent", shape=box, style=filled, color=lightpink];
    Output [label="Automated Workflow", shape=oval, style=filled, color=lightblue];

    Goal -> Planner -> Executor -> Validator -> Output;
}
""")

st.markdown("""
**Goal → Nova Planner Agent → Executor Agents → Validator Agent**

- **Planner Agent:** Amazon Nova 2 Lite generates a structured workflow plan
- **Executor Agents:** Simulated enterprise agents execute each step
- **Validator Agent:** Verifies that each workflow step completed successfully
""")

st.subheader("📊 Workflow Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Model", "Nova 2 Lite")

with col2:
    st.metric("System", "Amazon Bedrock")

with col3:
    st.metric("Mode", "Agentic Workflow")

goal = st.text_input("🎯 Describe the enterprise workflow you want to automate")



if st.button("Run AutoPilot"):
    if not goal:
        st.warning("Please enter an enterprise goal.")
        st.stop()
    start_time = time.time()

    # 🧠 Planner Agent (Nova Lite)
    with st.spinner("AutoPilot AI planning workflow using Nova..."):
        plan_text = generate_workflow(goal)
        plan = [p for p in plan_text.split("\n") if p.strip()]
        st.success(f"Nova generated {len(plan)} workflow steps")

    st.subheader("🧠 Generated Workflow Plan")
    for step in plan:
        st.write(f"✅ {step.strip()}")

    # ⚙️ Executor Agent
    st.subheader("⚙️ Execution Results")

    progress_bar = st.progress(0)
    status_text = st.empty()

    results = []

    for i, step in enumerate(plan):
        status_text.write(f"⚙️ Executing: {step}")
        
        result = execute_plan([step])[0]
        results.append(result)

        st.write("⚡", result)

        progress_bar.progress((i + 1) / len(plan))

    status_text.write("✅ Workflow execution complete.")

    # 🔍 Validator Agent
    validations = validate_results(results)
    st.subheader("🔍 Validation")
    for v in validations:
        st.write("🟢", v)
    end_time = time.time()

    st.success(f"🚀 Workflow completed in {round(end_time - start_time, 2)} seconds")