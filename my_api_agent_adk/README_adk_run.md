# my_api_agent_adk

A Google ADK agent that adds two numbers by calling the Addition API using a Swagger/OpenAPI specification. Run using `adk run` command.

## Prerequisites

- Python 3.10+
- Google ADK CLI installed
- Google AI Studio API Key — get one at https://aistudio.google.com/apikey
- Addition API running on `http://localhost:8085`

## Project Structure

```
my_api_agent_adk/
├── agent.py                          # Agent definition with root_agent
├── __init__.py                       # Exposes root_agent to ADK
├── AdditionOfTwoVariables-1.0.0.yaml # Swagger spec for Addition API
├── .env                              # API keys (never commit this)
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

## Setup

### 1. Clone the project

```bash
git clone <your-repo-url>
cd my_api_agent_adk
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

Add your API key to `.env`:

```
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false
```

### 5. Start the Addition API

Make sure your Addition Spring Boot API is running on port `8081`:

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

```bash
# Go to parent folder of my_api_agent_adk
cd ..

# Run the agent
adk run my_api_agent_adk
```

```bash
# ADK starts interactive prompt
User: add 10 and 20
Agent: The result of adding 10 and 20 is 30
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


