# LLM-Powered Multi-Agent Document Intelligence & SQL Query System

A scalable, production-ready multi-agent AI system that enables natural language database querying and automated document intelligence using Large Language Models (LLMs), OCR, and modular backend architecture.

This system allows users to interact with databases and documents conversationally while orchestrating specialized AI agents to perform intelligent routing, extraction, and query execution.

---

## Overview

This project implements an intelligent backend system that combines LLM reasoning, agent orchestration, and document processing to automate data extraction and database interaction.

Core capabilities include:

- Natural language → SQL query generation and execution
- Automated document classification and structured field extraction
- Multi-agent orchestration with intelligent intent routing
- Production-grade backend architecture using Flask
- Modular and scalable system design with Docker support

---

## Architecture

```
User / Streamlit UI
        ↓
Flask API Routes
        ↓
Intent Router Agent
        ↓
├── SQL Agent
│      ↓
│      LLM
│      ↓
│      SQL Validator
│      ↓
│      MySQL Database
│
├── Document Agent
│      ↓
│      OCR
│      ↓
│      GPT-4
│      ↓
│      Structured Data
│
└── QnA Agent
       ↓
       LLM Response

        ↓
Response returned to user


### Production-Grade Backend
- Flask-based REST API architecture
- Controller-Service-Repository pattern
- Middleware for logging, security, and authentication
- Modular and maintainable code structure

### Dockerized Deployment
- Fully containerized backend
- Easy deployment and scalability
- Environment-independent setup

---

## Tech Stack

**Backend**
- Flask
- Python
- REST APIs

**AI / LLM**
- OpenAI GPT-4
- Prompt Engineering

**Document Processing**
- OCR
- GPT-4 Vision

**Database**
- MySQL
- SQL

**Architecture**
- Multi-Agent Architecture
- Controller-Service-Repository Pattern

**DevOps**
- Docker
- Docker Compose

**Frontend**
- Streamlit

---

```

---

## How It Works

### SQL Query Flow

1. User sends natural language query
2. Intent Router identifies SQL intent
3. SQL Agent generates SQL using LLM
4. Query validated for safety
5. Query executed on MySQL database
6. Results returned to user

---

### Document Processing Flow

1. User uploads document
2. OCR extracts text
3. LLM classifies document type
4. LLM extracts structured fields
5. Structured output returned

---

## Installation and Setup

### Clone repository

```bash
git clone https://github.com/CaLYPsO19/llm-sql-agent-document-intelligence.git
cd llm-sql-agent-document-intelligence

```
