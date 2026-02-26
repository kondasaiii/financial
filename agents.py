import os
from dotenv import load_dotenv
from crewai import Agent, LLM

load_dotenv()

llm = LLM(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.3
)

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents and provide structured insights based on actual document content.",
    backstory="Experienced financial analyst specializing in interpreting corporate earnings reports and financial statements.",
    verbose=False,
    allow_delegation=False,
    llm=llm
)

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Identify financial risks and potential red flags within the document.",
    backstory="Expert in financial risk evaluation and regulatory compliance.",
    verbose=False,
    allow_delegation=False,
    llm=llm
)

investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide balanced investment recommendations based strictly on analyzed financial signals.",
    backstory="Professional investment advisor focused on long-term value and risk-adjusted returns.",
    verbose=False,
    allow_delegation=False,
    llm=llm
)