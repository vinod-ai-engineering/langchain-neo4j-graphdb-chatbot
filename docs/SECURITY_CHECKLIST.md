# Security Checklist

Before publishing this project on GitHub, verify the following:

- No real OpenAI API key is committed.
- No real Neo4j password is committed.
- No production IP address is committed.
- `.env` is listed in `.gitignore`.
- Only `.env.example` is committed.
- Sample data is synthetic and does not contain customer data.
- The app uses read-only prompt instructions.
- Public demo instances are shut down when not used.

## Recommended secret handling

Use environment variables:

```python
import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
```

## GitHub secret scan command

```bash
grep -R "sk-" .
grep -R "NEO4J_PASSWORD=" .
grep -R "bolt://" .
```

If you accidentally commit a real key, revoke it immediately and create a new one.
