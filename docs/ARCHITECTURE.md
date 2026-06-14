# Architecture

## High-level architecture

```mermaid
flowchart TD
    A[User Browser] --> B[Chainlit Chat UI]
    B --> C[LangChain Application]
    C --> D[GraphCypherQAChain]
    D --> E[OpenAI LLM]
    E --> F[Generated Cypher Query]
    F --> G[Neo4jGraph Connector]
    G --> H[Neo4j Graph Database]
    H --> I[Raw Graph Results]
    I --> J[Formatter LLM]
    J --> K[Readable Final Answer]
    K --> B
```

## Implementation flow

```mermaid
flowchart TD
    A[Create Neo4j Sandbox or Neo4j Instance] --> B[Delete Default Data]
    B --> C[Generate Synthetic Travel Data]
    C --> D[Create Graph Nodes]
    D --> E[Create Graph Relationships]
    E --> F[Connect LangChain to Neo4j]
    F --> G[Read Enhanced Graph Schema]
    G --> H[Create Cypher Generation Prompt]
    H --> I[Configure GraphCypherQAChain]
    I --> J[Build Chainlit Chat UI]
    J --> K[Run Application]
    K --> L[Ask Natural Language Questions]
    L --> M[Generate and Execute Cypher]
    M --> N[Return Human-readable Answer]
```

## Main components

| Component | Purpose |
|---|---|
| Chainlit | Browser-based chat UI |
| LangChain | Orchestration layer between user input, LLM, and Neo4j |
| GraphCypherQAChain | Converts natural-language questions into Cypher queries |
| Neo4jGraph | LangChain connector for Neo4j |
| OpenAI LLM | Understands questions, generates Cypher, formats answers |
| Neo4j | Stores connected graph data |
| Faker | Creates safe synthetic sample data |

## Why Neo4j is useful here

Neo4j is useful when data is relationship-heavy. In this project, users are connected to bookings, bookings are connected to flights and hotels, flights are connected to airlines and cities, and hotels are connected to cities. A graph database makes these relationships easier to query and explain.
