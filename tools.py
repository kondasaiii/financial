import os
import re
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()


class FinancialDocumentTool:

    @staticmethod
    def read_data_tool(path: str) -> str:
        """
        Reads a PDF file and extracts full text content.
        """
        loader = PyPDFLoader(path)
        documents = loader.load()

        full_text = ""
        for doc in documents:
            full_text += doc.page_content + "\n"

        return full_text

    @staticmethod
    def analyze_financial_text(text: str) -> str:
        """
        Performs simple keyword-based financial signal analysis.
        """
        text_lower = text.lower()

        revenue_mentions = len(re.findall(r"\brevenue\b", text_lower))
        profit_mentions = len(re.findall(r"\bprofit\b", text_lower))
        loss_mentions = len(re.findall(r"\bloss\b", text_lower))
        debt_mentions = len(re.findall(r"\bdebt\b", text_lower))
        risk_mentions = len(re.findall(r"\brisk\b", text_lower))

        summary = f"""
Financial Analysis Summary:
--------------------------------
Revenue Mentions: {revenue_mentions}
Profit Mentions: {profit_mentions}
Loss Mentions: {loss_mentions}
Debt Mentions: {debt_mentions}
Risk Mentions: {risk_mentions}
"""

        strengths = []
        risks = []

        # Strength indicators
        if revenue_mentions > 5:
            strengths.append("Strong revenue discussion indicates operational scale.")
        if profit_mentions > loss_mentions:
            strengths.append("Profit indicators exceed loss mentions.")

        # Risk indicators
        if loss_mentions > profit_mentions:
            risks.append("Loss signals exceed profit signals.")
        if debt_mentions > 5:
            risks.append("High debt exposure detected.")
        if risk_mentions > 5:
            risks.append("Frequent risk disclosures found in document.")

        recommendation = "\nInvestment Recommendation:\n"

        if risks and not strengths:
            recommendation += "High Risk Profile – Further due diligence required."
        elif strengths and not risks:
            recommendation += "Potentially Positive – Consider detailed financial modeling."
        else:
            recommendation += "Mixed Signals – Balanced review recommended."

        final_output = (
            summary
            + "\nStrength Indicators:\n- "
            + "\n- ".join(strengths if strengths else ["No strong positive signals detected."])
            + "\n\nRisk Indicators:\n- "
            + "\n- ".join(risks if risks else ["No major risk signals detected."])
            + "\n\n"
            + recommendation
        )

        return final_output