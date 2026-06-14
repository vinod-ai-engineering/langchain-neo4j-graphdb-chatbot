# Project Summary

## Project name

Natural Language Graph Database QA Chatbot using LangChain and Neo4j

## Objective

The goal of this project is to allow users to ask natural-language questions over connected travel booking data stored in Neo4j. Instead of manually writing Cypher queries, users can ask questions in English and receive clean, readable answers.

## What was implemented

- Created a Neo4j graph database.
- Generated synthetic travel booking data using Python and Faker.
- Created graph nodes for users, cities, airlines, flights, hotels, and bookings.
- Created graph relationships such as `HAS_BOOKING`, `INCLUDES_FLIGHT`, `INCLUDES_HOTEL`, `BOOKED_FLIGHT`, and `BOOKED_HOTEL`.
- Connected LangChain to Neo4j using `Neo4jGraph`.
- Used `GraphCypherQAChain` to generate Cypher queries from natural-language questions.
- Added a custom Cypher generation prompt to improve query accuracy.
- Added a response formatter to make database results human-readable.
- Built a Chainlit chat interface for user interaction.

## What problem it solves

Business users may not know Cypher or graph database query syntax. This project allows them to query graph data using plain English.

## Example

User question:

```text
Show total bookings per airline
```

Generated query:

```cypher
MATCH (:User)-[:BOOKED_FLIGHT]->(f:Flight)
RETURN f.airline AS airline, count(*) AS totalBookings
ORDER BY totalBookings DESC
```

Final answer:

```text
Total bookings by airline:
1. Emirates - 5 bookings
2. Qatar Airways - 4 bookings
3. Lufthansa - 3 bookings
```

## Key learnings

- How to model relationship-heavy data in Neo4j.
- How LangChain connects LLMs to graph databases.
- How Text-to-Cypher works.
- How to design prompts that restrict the LLM to a known schema.
- How to build a simple LLM-powered chat UI using Chainlit.
- Why graph databases are useful for connected data.
