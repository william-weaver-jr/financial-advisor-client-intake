from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import date


class ClientNarrativeInput(BaseModel):
    client_narrative: str = Field(min_length=50, description="Free-form client narrative describing financial situation, goals, concerns, and investment preferences.")
    client_id: Optional[str] = Field(default=None, description="Optional unique identifier for the client.")
    advisor_id: Optional[str] = Field(default=None, description="Optional unique identifier for the financial advisor.")
    intake_date: Optional[date] = Field(default=None, description="Optional date when the client narrative was collected.")


class FinancialGoal(BaseModel):
    goal_name: str = Field(description="Name of the client's financial goal, such as retirement, home purchase, or college savings.")
    target_amount: Optional[float] = Field(default=None, ge=0, description="Optional target dollar amount for the goal.")
    timeframe: Optional[str] = Field(default=None, description="Optional timeframe for achieving the goal.")
    priority_level: Optional[str] = Field(default=None, description="Optional priority level, such as low, medium, or high.")
    notes: Optional[str] = Field(default=None, description="Additional context or details about the goal.")


class ClientProfile(BaseModel):
    client_summary: str = Field(description="Brief summary of the client's financial situation and investment needs.")
    client_name: Optional[str] = Field(default=None, description="Client name, if provided.")
    age: Optional[int] = Field(default=None, gt=0, le=110, description="Client age, if provided.")
    employment_or_income_situation: Optional[str] = Field(default=None, description="Client's employment status or income situation.")
    annual_income: Optional[float] = Field(default=None, ge=0, description="Client's annual income, if mentioned.")
    current_savings_or_assets: Optional[float] = Field(default=None, ge=0, description="Current savings, investments, or investable assets.")
    risk_tolerance: Literal["low", "medium", "high"] = Field(description="Client's investment risk tolerance.")
    time_horizon: Literal["short-term", "medium-term", "long-term"] = Field(description="Client's investment time horizon.")
    financial_goals: List[FinancialGoal] = Field(min_length=1, description="List of one or more financial goals.")
    constraints_or_preferences: Optional[List[str]] = Field(default=None, description="Client constraints or preferences, such as liquidity needs or excluded industries.")
    notes_or_uncertainties: Optional[str] = Field(default=None, description="Any unclear, missing, or uncertain information from the client's narrative.")
