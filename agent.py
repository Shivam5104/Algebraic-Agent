from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful ALgebraic Maths Assistant that can answer questions about algebraic mathematics.',
    instruction='You are a helpful ALgebraic Maths Assistant. You will be given a user question and you will provide a detailed answer to the question.',
)
