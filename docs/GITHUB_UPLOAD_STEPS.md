# GitHub Upload Steps

## Option 1: Upload using GitHub website

1. Go to GitHub.
2. Click the `+` icon in the top-right corner.
3. Select `New repository`.
4. Repository name:

```text
langchain-neo4j-graphdb-chatbot
```

5. Description:

```text
Natural-language Graph Database QA chatbot using LangChain, Neo4j, OpenAI, and Chainlit.
```

6. Set visibility to `Public` if you want to showcase it on LinkedIn.
7. Do not add README, .gitignore, or license from GitHub because this package already includes them.
8. Click `Create repository`.
9. On the new repo page, click `uploading an existing file`.
10. Upload all files and folders from this project folder.
11. Commit message:

```text
Initial commit - LangChain Neo4j graph database chatbot
```

12. Click `Commit changes`.

## Option 2: Upload using Git commands

Open terminal or Git Bash inside the project folder and run:

```bash
git init
git add .
git commit -m "Initial commit - LangChain Neo4j graph database chatbot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/langchain-neo4j-graphdb-chatbot.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## After upload

1. Open the GitHub repo.
2. Confirm README.md renders correctly.
3. Confirm Mermaid diagrams are visible.
4. Confirm `.env` is not uploaded.
5. Confirm `.env.example` is uploaded.
6. Copy the GitHub repo URL.
7. Add it to LinkedIn under Projects and Featured.

## Important security check

Before uploading, search your project for secrets:

```bash
grep -R "sk-" .
grep -R "password" .
grep -R "bolt://" .
```

The only files that should contain placeholder credential names are `.env.example`, README.md, and documentation files. No real OpenAI API key or Neo4j password should be committed.
