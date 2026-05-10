# my_api_agent

A Google ADK agent that adds two numbers by calling the Addition API using a Swagger/OpenAPI specification.

## Prerequisites

- Python 3.10+
- Google AI Studio API Key — get one at https://aistudio.google.com/apikey
- Addition API running on `http://localhost:8085`

## Project Structure

```
my_api_agent/
├── agent.py                          # Agent definition
├── __init__.py                       # Exposes agent to ADK
├── AdditionOfTwoVariables-1.0.0.yaml # Swagger spec for Addition API
├── .env                              # API keys (never commit this)
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

## Setup

### 1. Clone the project

```bash
git clone <your-repo-url>
cd my_api_agent
```

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create `.env` file

```bash
cp .env.example .env
```

Add your API key to `.env`:

```
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false
```

### 5. Start the Addition API

Make sure your Addition Spring Boot API is running on port `8085`:

```bash
cd your_addition_api_project
./mvnw spring-boot:run
```

Verify it is running:

```bash
curl -X POST http://localhost:8085/add \
  -H "Content-Type: application/json" \
  -d '{"number_1": 10, "number_2": 20}'

# Expected response:
# {"result": 30}
```

## How to Run

### Option 1 — Run with Python directly

```bash
python agent.py

# You: add 10 and 20
# Agent: The result of adding 10 and 20 is 30
```

### Option 2 — Run with ADK API Server (Swagger UI)

```bash
cd ..
adk api_server my_api_agent

# Open browser at:
# http://localhost:8000/docs
```

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GOOGLE_API_KEY` | Yes | Google AI Studio API key |
| `GOOGLE_GENAI_USE_VERTEXAI` | Yes | Set to `false` for Google AI |

## Dependencies

| Package | Purpose |
|---|---|
| `google-adk` | ADK framework |
| `pyyaml` | Read swagger YAML file |
| `python-dotenv` | Load `.env` file |

## Troubleshooting

**API key error**
```
ValueError: No API key was provided
```
Make sure `.env` file exists and has `GOOGLE_API_KEY` set.

**Connection error**
```
httpx.ConnectError: All connection attempts failed
```
Make sure your Addition API is running on `http://localhost:8085`.

**Wrong result returned**
Check swagger `servers` URL points to `http://localhost:8085` and not SwaggerHub mock URL.
