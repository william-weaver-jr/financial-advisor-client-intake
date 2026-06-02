# Output Model Design

The LLM should extract structured financial planning information from a client’s narrative. The main output should represent a client profile for investment portfolio planning.

The output should include:

\- Client name, if provided

\- Age, if provided

\- Employment or income situation

\- Annual income, if mentioned

\- Current savings or investable assets

\- Risk tolerance, such as low, medium, or high

\- Investment time horizon, such as short-term, medium-term, or long-term

\- Financial goals

\- Any constraints or preferences, such as avoiding certain industries, needing liquidity, or preferring socially responsible investments

\- Notes or uncertainties where the client’s narrative is unclear

A client may have multiple financial goals, so goals should be modeled as a list. Each goal should include a goal name, target amount if mentioned, timeframe if mentioned, priority level, and any relevant notes.

Required fields should include the client narrative summary, risk tolerance, time horizon, and financial goals. Optional fields should include name, age, income, current assets, constraints, and investment preferences because clients may not always provide those details in the narrative.

# Input Model Design

The app will receive a client narrative as input. This should be a text field containing the client’s free-form description of their financial situation, goals, concerns, and investment preferences.

The input should include:

\- Client narrative text

\- Optional client ID

\- Optional advisor ID

\- Optional date of intake

Validation rules should ensure that the client narrative is not empty and has enough detail to be useful. For example, the narrative should have a minimum length so the LLM has enough context to extract meaningful financial planning information.

The client ID and advisor ID should be text fields if included. The intake date should be a valid date. The narrative should be required because it is the main input the app needs to process.

# Examples

Example 1:

“I’m 38 years old and earn about $140,000 a year. My spouse and I have around $85,000 saved, but most of it is sitting in cash. I want to invest more aggressively because retirement is still 25 years away, but I also need to keep some money available because we may buy a larger home in the next two years. I’m comfortable with some market volatility, but I don’t want to take reckless risks. My top goals are retirement savings, saving for a home upgrade, and starting college funds for our children.”

Example 2:

“I’m 56 and planning to retire within the next 8 to 10 years. I have about $620,000 across retirement accounts and brokerage accounts. I’m more focused on protecting what I’ve built than chasing high returns. I’d like a portfolio that generates steady growth and some income. I’m also interested in avoiding tobacco and gambling companies. My main goals are retirement income, reducing investment risk, and leaving money behind for my family.”