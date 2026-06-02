from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import date

# from dotenv import load_dotenv
# load_dotenv()

# Define the Pydantic models
class ClientNarrativeInput(BaseModel):
    client_narrative: str = Field(min_length=50, description="Free-form client narrative describing financial situation, goals, concerns, and investment preferences.")
    client_id: Optional[str] = Field(default=None, description="Optional unique identifier for the client.")
    advisor_id: Optional[str] = Field(default=None, description="Optional unique identifier for the financial advisor.")
    intake_date: Optional[date] = Field(default=None, description="Optional date when the client narrative was collected.")

class FinancialGoal(BaseModel):
    goal_name: str = Field(description="Name of the client's financial goal, such as retirement, home purchase, or college savings.")
    target_amount: Optional[float] = Field(default=None, ge=0, description="Optional target dollar amount for the goal.")
    timeframe: Optional[str] = Field(default=None, description="Optional timeframe for achieving the goal.")
    priority_level: Optional[str] = Field(default=None, description="Optional priority level, such as low, medium, or high.",)
    notes: Optional[str] = Field(default=None, description="Additional context or details about the goal.")

class ClientProfile(BaseModel):
    client_summary: str = Field(description="Brief summary of the client's financial situation and investment needs.")
    client_name: Optional[str] = Field(default=None, description="Client name, if provided.")
    age: Optional[int] = Field(default=None, gt=0, le=110, description="Client age, if provided.")
    employment_or_income_situation: Optional[str] = Field(default=None, description="Client's employment status or income situation.")
    annual_income: Optional[float] = Field(default=None,ge=0, description="Client's annual income, if mentioned.")
    current_savings_or_assets: Optional[float] = Field(default=None, ge=0, description="Current savings, investments, or investable assets.")
    risk_tolerance: Literal["low", "medium", "high"] = Field(description="Client's investment risk tolerance.")
    time_horizon: Literal["short-term", "medium-term", "long-term"] = Field(description="Client's investment time horizon." )
    financial_goals: List[FinancialGoal] = Field(min_length=1, description="List of one or more financial goals.")
    constraints_or_preferences: Optional[List[str]] = Field(default=None, description="Client constraints or preferences, such as liquidity needs or excluded industries.")
    notes_or_uncertainties: Optional[str] = Field(default=None, description="Any unclear, missing, or uncertain information from the client's narrative.")

model = init_chat_model("gpt-4o-mini", model_provider="openai")
structured_llm = model.with_structured_output(ClientProfile)

prompt_template_str = """
You are a helpful financial data extraction assistant.

Your task is to read a financial client narrative and extract structured data that can be used to create an investment client profile.

Extract only information that is directly stated or strongly implied by the client narrative. Do not invent details. If a detail is not provided, leave it as null or an empty list where appropriate.

The output should align with the ClientProfile model, including:
- client_summary: A concise summary of the client's financial situation, goals, and investment needs.
- client_name: The client's name, if provided.
- age: The client's age, if provided.
- employment_or_income_situation: The client's employment status, income situation, or household financial context.
- annual_income: The client's annual income as a number, if mentioned.
- current_savings_or_assets: Current savings, investments, retirement accounts, brokerage accounts, or investable assets as a number, if mentioned.
- risk_tolerance: Must be one of: "low", "medium", or "high".
- time_horizon: Must be one of: "short-term", "medium-term", or "long-term".
- financial_goals: A list of financial goals. Each goal should include:
  - goal_name: The name of the goal.
  - target_amount: The target dollar amount, if mentioned.
  - timeframe: The stated or implied timeframe for the goal.
  - priority_level: The priority of the goal, if clear.
  - notes: Additional context about the goal.
- constraints_or_preferences: A list of investment constraints, liquidity needs, ethical preferences, industry exclusions, or other portfolio preferences.
- notes_or_uncertainties: Any important missing, unclear, or ambiguous information.

Classification guidance:

Risk tolerance:
- Use "low" when the client emphasizes protecting assets, avoiding volatility, reducing risk, or preserving capital.
- Use "medium" when the client is comfortable with some volatility but does not want aggressive or reckless risk.
- Use "high" when the client clearly wants aggressive growth and accepts significant volatility.
Time horizon:
- Use "short-term" for goals or investment needs within about 0 to 3 years.
- Use "medium-term" for goals around 3 to 10 years.
- Use "long-term" for goals beyond 10 years, such as retirement in 20+ years.

Important instructions:
- Return structured data only.
- Do not provide financial advice.
- Do not recommend investments.
- Do not include explanations outside the structured output.
- Use null for missing optional fields.
- Use an empty list if no goals, constraints, or preferences are identified.
- Preserve the client’s intent accurately and avoid assumptions beyond the narrative.

Client narrative:
{input}
"""

prompt_template = PromptTemplate.from_template(prompt_template_str)


def get_response(input):
    prompt = prompt_template.format(input=input)
    try:
      response = structured_llm.invoke(prompt)
      return response
    except Exception as e:
      print(f"Error: {e}") 

example_prompt_one = """
I’m 38 years old and earn about $140,000 a year. My spouse and I have around $85,000 saved, \
but most of it is sitting in cash. I want to invest more aggressively because retirement is still 25 years away, \
but I also need to keep some money available because we may buy a larger home in the next two years. \
I’m comfortable with some market volatility, but I don’t want to take reckless risks. My top goals are retirement \
savings, saving for a home upgrade, and starting college funds for our children.
"""
print(get_response(example_prompt_one))
