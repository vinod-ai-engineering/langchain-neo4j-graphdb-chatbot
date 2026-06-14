# Interview Q&A

## 1. What is this project?

This is a natural-language Graph Database QA chatbot. It allows users to ask questions in English over a Neo4j graph database. LangChain converts the question into a Cypher query, Neo4j executes the query, and the final answer is shown in a Chainlit chat UI.

## 2. Why did you use Neo4j?

Neo4j is useful for connected data. In this project, users are connected to bookings, bookings are connected to flights and hotels, flights are connected to airlines and cities, and hotels are connected to cities. These relationships are easier to model and query in a graph database.

## 3. What is LangChain doing here?

LangChain acts as the orchestration layer. It connects the user's question, the LLM, the Neo4j schema, and the graph database query execution flow. The main LangChain component used is `GraphCypherQAChain`.

## 4. What is GraphCypherQAChain?

`GraphCypherQAChain` is a LangChain chain that helps convert natural-language questions into Cypher queries. It uses the Neo4j schema and an LLM to generate a valid Cypher query, executes it against Neo4j, and returns the result.

## 5. What is Chainlit?

Chainlit is the chat UI framework. It provides the browser-based interface where the user types questions and receives answers.

## 6. Is this traditional RAG?

No. Traditional RAG usually uses documents, chunks, embeddings, vector databases, and retrieved text chunks. This project is better described as Graph QA or Text-to-Cypher. It is related to Graph RAG concepts, but it is not vector-based RAG.

## 7. How does the user question become an answer?

Flow:

1. User asks a question in Chainlit.
2. LangChain sends the question and Neo4j schema to the LLM.
3. The LLM generates a Cypher query.
4. Neo4j executes the query.
5. The raw result is returned.
6. A formatter LLM converts the result into readable text.
7. Chainlit displays the answer.

## 8. What are the main risks?

The main risks are incorrect Cypher generation, unsafe queries, schema mismatch, and exposing secrets. This project reduces risk by using schema-based prompts, Cypher validation, environment variables, and no hardcoded credentials.

## 9. How would you improve this project?

Potential improvements:

- Add authentication.
- Add query logging.
- Add role-based access control.
- Restrict queries to read-only operations.
- Add test cases for known questions and expected Cypher.
- Add Docker deployment.
- Replace Neo4j Sandbox with managed Neo4j Aura or a production Neo4j instance.
- Add a FastAPI endpoint for integration with other apps.
