# AutoPilot AI — Enterprise Workflow Engine powered by Amazon Nova

AutoPilot AI is an agentic enterprise workflow engine that converts high-level business goals into structured execution pipelines using Amazon Nova.

The system demonstrates how large language models can orchestrate complex workflows through AI planning, execution agents, and validation.

## Architecture

Goal → Nova Planner Agent → Executor Agents → Validator Agent → Automated Workflow

Amazon Nova 2 Lite acts as the planner that converts natural language goals into executable workflow steps.

## Example Workflow

User Goal:
Generate weekly sales report

Generated Workflow:
1. Define report parameters
2. Retrieve sales data
3. Filter and aggregate data
4. Generate report format
5. Review report for accuracy
6. Distribute report to stakeholders

## Technologies Used

- Amazon Nova 2 Lite
- Amazon Bedrock
- Python
- Streamlit
- Multi-agent architecture

## Running the Project

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## AWS Setup (Amazon Bedrock)

This project uses **Amazon Nova via Amazon Bedrock** to generate workflow plans.

Before running the application, configure AWS credentials:

aws configure

Provide the following:

AWS Access Key ID  
AWS Secret Access Key  
Region: us-east-1  

Make sure your AWS account has access to **Amazon Bedrock** and the **Amazon Nova Lite model**.

Once configured, run the application:

streamlit run app.py

## Hackathon

Built for the **Amazon Nova AI Hackathon**.

This project demonstrates how Amazon Nova can power intelligent workflow automation systems.