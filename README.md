# Natural Language Graph Database QA Chatbot using LangChain and Neo4j

This project is a natural-language chatbot that allows users to ask business questions over a Neo4j graph database. It uses LangChain to convert plain-English questions into Cypher queries, Neo4j to execute those queries, OpenAI to understand and format responses, and Chainlit to provide a browser-based chat interface.

## What this project does

The application lets users ask questions such as:

- List all airlines
- How many users booked flights?
- Show total bookings per airline
- List hotels by city
- Which users booked hotels?

The system then:

1. Reads the user's natural-language question.
2. Sends the question and Neo4j schema to the LLM.
3. Generates a Cypher query.
4. Executes the Cypher query against Neo4j.
5. Formats the raw database result into a readable answer.
6. Displays the answer in Chainlit.

## Architecture

```mermaid
flowchart TD
    A[User asks question in Chainlit] --> B[LangChain GraphCypherQAChain]
    B --> C[OpenAI LLM understands question]
    C --> D[LLM generates Cypher query]
    D --> E[Neo4jGraph executes query]
    E --> F[Neo4j Graph Database returns results]
    F --> G[Formatter LLM cleans output]
    G --> H[Chainlit displays final answer]
```

## Graph data model

```mermaid
flowchart LR
    U[User] -->|HAS_BOOKING| B[Booking]
    B -->|INCLUDES_FLIGHT| F[Flight]
    B -->|INCLUDES_HOTEL| H[Hotel]
    U -->|BOOKED_FLIGHT| F
    U -->|BOOKED_HOTEL| H
    F -->|OPERATED_BY| A[Airline]
    F -->|DEPARTS_FROM| C1[City]
    F -->|ARRIVES_AT| C2[City]
    H -->|LOCATED_IN| C3[City]
```

## Tech stack

- Python
- LangChain
- LangChain Neo4j integration
- Neo4j Graph Database
- Cypher
- OpenAI
- Chainlit
- Faker
- Python dotenv

## Repository structure

```text
langchain-neo4j-graphdb-chatbot/
├── app.py
├── data_loader.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── docs/
    ├── ARCHITECTURE.md
    ├── GITHUB_UPLOAD_STEPS.md
    ├── INTERVIEW_QA.md
    ├── LINKEDIN_PROJECT_ENTRY.md
    ├── PROJECT_SUMMARY.md
    └── SAMPLE_QUESTIONS.md
```

## Setup instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/langchain-neo4j-graphdb-chatbot.git
cd langchain-neo4j-graphdb-chatbot
```

### 2. Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example file:

```bash
cp .env.example .env
```

Update `.env` with your own values:

```env
OPENAI_API_KEY=your_openai_api_key_here
NEO4J_URI=bolt://your-neo4j-host:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_neo4j_password_here
OPENAI_MODEL=gpt-4o-mini
```

Never commit the `.env` file to GitHub.

### 5. Load sample data into Neo4j

```bash
python data_loader.py
```

### 6. Run the Chainlit app

```bash
chainlit run app.py --host 0.0.0.0 --port 8080
```

Open the local URL shown in the terminal.

## Example questions

```text
List all airlines
How many users booked flights?
Show total bookings per airline
List hotels by city
Show all confirmed bookings
Which flights are operated by Emirates?
```

## Security note

This repository intentionally uses environment variables and `.env.example`. Do not hardcode OpenAI API keys, Neo4j passwords, server IP addresses, or any other secrets in the code.

## Project type

This is best described as a Graph Database QA project or Text-to-Cypher project. It is related to Graph RAG concepts, but it is not a traditional vector-based RAG project.

## Author

Vinod Kumar Dommaraju
