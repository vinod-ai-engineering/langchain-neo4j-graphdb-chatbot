# EC2 Deployment Guide

This guide explains how to run the Chainlit app on an Ubuntu EC2 instance.

## 1. Launch EC2

Recommended minimum instance size for demo:

```text
Ubuntu 24.04
2 vCPU
4 GB RAM
Inbound port: 8080
```

## 2. Connect to EC2

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

## 3. Install system dependencies

```bash
sudo apt update -y
sudo apt install python3-pip python3-venv git -y
```

## 4. Clone repo

```bash
git clone https://github.com/YOUR_USERNAME/langchain-neo4j-graphdb-chatbot.git
cd langchain-neo4j-graphdb-chatbot
```

## 5. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 6. Install dependencies

```bash
pip install -r requirements.txt
```

## 7. Create environment file

```bash
cp .env.example .env
nano .env
```

Add your own OpenAI and Neo4j credentials.

## 8. Load sample data

```bash
python data_loader.py
```

## 9. Run Chainlit

```bash
chainlit run app.py --host 0.0.0.0 --port 8080
```

Open:

```text
http://your-ec2-public-ip:8080
```

## Production note

For a real deployment, place Chainlit behind Nginx, add HTTPS, and use a process manager such as systemd or Docker.
