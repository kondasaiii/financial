from crewai import Task
from agents import financial_analyst

analyze_financial_document = Task(
    description="""
    Analyze the uploaded financial document text.

    Provide:
    1. Revenue overview
    2. Profit & Loss assessment
    3. Debt & Risk observations
    4. Investment recommendation
    5. Confidence level

    User Query: {query}
    Document Content:
    {document_text}
    """,
    expected_output="Structured financial analysis report.",
    agent=financial_analyst,
    input_variables=["query", "document_text"]
)