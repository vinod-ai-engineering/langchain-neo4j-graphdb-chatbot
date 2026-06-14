"""Chainlit app for a LangChain + Neo4j natural-language graph QA chatbot."""

import os

import chainlit as cl
from dotenv import load_dotenv
from langchain_core.prompts.prompt import PromptTemplate
from langchain_neo4j import GraphCypherQAChain, Neo4jGraph
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def require_env() -> None:
    missing = [
        name
        for name, value in {
            "OPENAI_API_KEY": OPENAI_API_KEY,
            "NEO4J_URI": NEO4J_URI,
            "NEO4J_USER": NEO4J_USER,
            "NEO4J_PASSWORD": NEO4J_PASSWORD,
        }.items()
        if not value
    ]
    if missing:
        raise EnvironmentError(f"Missing required environment variables: {', '.join(missing)}")


require_env()

# Connect LangChain to Neo4j.
graph = Neo4jGraph(
    url=NEO4J_URI,
    username=NEO4J_USER,
    password=NEO4J_PASSWORD,
    enhanced_schema=True,
)

CYPHER_GENERATION_TEMPLATE = """
Task: Generate a Cypher statement to query a Neo4j graph database.

Instructions:
- Use only the provided relationship types and properties in the schema.
- Do not use relationship types or properties that are not present in the schema.
- Return only the Cypher query. Do not include explanations, apologies, or markdown.
- Generate read-only queries only.

Schema:
{schema}

Examples:
# List all airlines
MATCH (a:Airline)
RETURN a.name AS airline

# Total number of bookings per airline
MATCH (:User)-[:BOOKED_FLIGHT]->(f:Flight)
RETURN f.airline AS airline, count(*) AS totalBookings
ORDER BY totalBookings DESC

# How many users booked flights?
MATCH (u:User)-[:BOOKED_FLIGHT]->(:Flight)
RETURN count(DISTINCT u) AS totalUsers

Question:
{question}
"""

CYPHER_GENERATION_PROMPT = PromptTemplate(
    input_variables=["schema", "question"],
    template=CYPHER_GENERATION_TEMPLATE,
)

llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)

chain = GraphCypherQAChain.from_llm(
    llm=llm,
    graph=graph,
    verbose=True,
    validate_cypher=True,
    cypher_prompt=CYPHER_GENERATION_PROMPT,
    return_direct=True,
    allow_dangerous_requests=True,
)

FORMATTER_TEMPLATE = """
You are a response formatter.
Convert the database result into a clean, human-readable answer.

Rules:
- Do not return raw JSON or Python dictionaries.
- If the result contains a count, write it as a sentence.
- If the result contains multiple items, use a numbered list or compact table.
- If the result is empty, say: No results found.
- Keep the response clear and business friendly.

Database result:
{input}
"""

formatter_prompt = PromptTemplate.from_template(FORMATTER_TEMPLATE)
formatter_chain = formatter_prompt | llm


@cl.on_chat_start
async def on_chat_start():
    await cl.Message(
        content=(
            "Welcome! Ask a question about the travel booking graph database.\n\n"
            "Examples:\n"
            "- List all airlines\n"
            "- How many users booked flights?\n"
            "- Show total bookings per airline\n"
            "- List hotels by city"
        )
    ).send()


@cl.on_message
async def main(message: cl.Message):
    query = message.content.strip()
    if not query:
        await cl.Message(content="Please enter a question about the graph database.").send()
        return

    try:
        result = chain.invoke({"query": query})
        formatted_result = formatter_chain.invoke({"input": result.get("result", result)})
        await cl.Message(content=str(formatted_result.content)).send()
    except Exception as exc:
        await cl.Message(
            content=(
                "I could not process that question. Please try a graph-related question, "
                f"such as 'List all airlines'.\n\nError: {exc}"
            )
        ).send()
