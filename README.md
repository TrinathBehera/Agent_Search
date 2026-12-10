
# AI Internship Support Ticket Assistant

An AI-powered support ticket assistant that searches and filters a support ticket dataset using natural-language prompts. The project combines a FastAPI backend, LangChain agents with Groq models, and a Streamlit web interface.

## Features

- Search tickets using ticket ID, status, category, priority, agent, issue keywords, dates, response time, resolution time, or customer rating
- Find open or escalated tickets
- Ask questions through a Streamlit interface
- Expose ticket search functionality through FastAPI endpoints

## Technology Stack

- Python 3.12
- FastAPI
- LangChain
- Groq
- Streamlit
- Pandas
- OpenPyXL
- Pydantic
- Uvicorn

## Project Structure

```text
Internship_Project/
|-- Documents/
|   `-- AI_Intern_support_tickets.xlsx
|-- src/
|   `-- Internship_Project/
|       |-- Main.py       # FastAPI application
|       |-- agent.py      # LangChain Groq agent
|       |-- Tools.py      # Ticket search tools
|       |-- streamlit.py  # Streamlit interface
|       `-- __init__.py
|-- pyproject.toml
|-- requirements.txt
`-- uv.lock
```

## Dataset

The application reads `Documents/AI_Intern_support_tickets.xlsx`. The dataset contains 500 ticket records with these fields:

- `ticket_id`
- `created_at`
- `category`
- `priority`
- `status`
- `response_time_hrs`
- `resolution_time_hrs`
- `agent_id`
- `customer_rating`
- `issue_summary`

## Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/) package manager
- A Groq API key

## Installation

1. Clone the repository and enter the project directory:

   ```powershell
   git clone <repository-url>
   cd Internship_Project
   ```

2. Install the dependencies:

   ```powershell
   uv sync
   ```

3. Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

4. Update the Excel file path in `src/Internship_Project/Tools.py` if it differs from the current workspace path.

## Running the Application

Start the FastAPI backend from the project root:

```powershell
uv run uvicorn src.Internship_Project.Main:app --reload --host 127.0.0.1 --port 8000
```

In a second terminal, start the Streamlit interface:

```powershell
uv run streamlit run src/Internship_Project/streamlit.py
```

Open `http://localhost:8501` in your browser.

## API Usage

### Check the API

```powershell
curl http://127.0.0.1:8000/hello
```

Example response:

```json
{
  "message": "Hello from FastAPI"
}
```

### Send a Prompt

```powershell
curl -X POST "http://127.0.0.1:8000/prompts" `
  -H "Content-Type: application/json" `
  -d '{"prompt":"Find open tickets with high priority"}'
```

Example prompts:

- `Find all billing tickets`
- `Show unresolved tickets`
- `Find ticket TKT-001`
- `Show tickets with a customer rating below 3`
- `Find tickets created after 2024-01-01`

## Available LangChain Tools

### Search_Tickets

Filters tickets using optional criteria including:

- `ticket_id`
- `status`
- `category`
- `priority`
- `agent_id`
- `issue_keyword`
- `start_date`
- `end_date`
- `max_response_hrs`
- `min_resolution_hrs`
- `max_resolution_hrs`
- `min_rating`
- `max_rating`
- `limit`

### Find_Unsolved_Tickets

Returns tickets whose status is `open` or `escalated`. The default result limit is 10 tickets.

## Configuration

The Groq model configuration is defined in `src/Internship_Project/agent.py`:

- Model: `openai/gpt-oss-120b`
- Temperature: `0.5`

Keep the `GROQ_API_KEY` value private and do not commit `.env` to source control.
