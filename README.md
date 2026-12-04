# Linux Assistant Agent

An experimental **command-line Linux assistant client** that turns natural-language requests into structured responses and shell commands using a separately hosted model API.

You describe a task in the terminal. The client sends the request to an API, displays the model's explanation, and processes the commands returned by that API.

> [!WARNING]
> **This project executes model-generated commands automatically. Its current command policy is a small denylist, not a secure sandbox or a complete allow-list. Do not use it on a production machine, with a privileged account, or on a system containing important data. Review commands manually and test only in a disposable VM or container.**

## How it works

```mermaid
flowchart TD
    A[User enters a request] --> B[CLI]
    B --> C[Remote model API]
    C --> D[Validate structured response]
    D --> E[Display assistant response]
    D --> F[Check each command]
    F -->|Blocked| G[Print block reason]
    F -->|Allowed by current policy| H[Run with subprocess]
    H --> I[Print output and exit code]
```

1. The CLI reads a request from the user.
2. `api_client.py` sends it to the configured inference service.
3. The response is validated with a Pydantic model.
4. The assistant's text is displayed.
5. Each returned command passes through a basic command check.
6. Commands that pass the current check are launched with `subprocess.run()` and `shell=False`.

## Tech stack

- Python 3.12+
- [httpx](https://www.python-httpx.org/) for HTTP requests
- [Pydantic](https://docs.pydantic.dev/) for response validation
- python-dotenv for local configuration
- Python subprocess for command execution
- uv for dependency management

## API contract

This repository contains the **client**, not the model-serving backend. You must provide an API compatible with the following contract.

### Request

```http
POST /generate
Content-Type: application/json
X-API-KEY: <your-api-key>

{
  "request": "Show available disk space"
}
```

### Expected response

```json
{
  "response": "I will check the available disk space.",
  "commands": [
    "df -h"
  ]
}
```

`API_BASE_URL` should be the base URL of your service. The client appends `/generate` to it. The server must authenticate the `X-API-KEY` header and return a JSON object containing a string `response` and a list of string `commands`.

## Getting started

### Prerequisites

Install Python 3.12 or newer and uv.

### 1. Clone and install

```bash
git clone https://github.com/Nayab-Gauhar/linux-assistant-agent.git
cd linux-assistant-agent
uv sync
```

### 2. Configure the API

Create a local environment file:

```bash
cp .env.example .env
```

Set the connection details for your model API:

```dotenv
API_BASE_URL=http://127.0.0.1:8000
API_KEY=your_api_key
```

Replace the example URL and key with the values for your own backend.

### 3. Start the assistant

```bash
uv run linux-assistant-agent
```

Enter a request at the `You:` prompt. Type `exit` or `quit` to leave the interactive session.

## Project structure

```text
src/linux_assistant_agent/
├── main.py            # Interactive terminal loop
├── agent.py           # Coordinates model responses and command execution
├── api_client.py      # Calls the remote /generate endpoint
├── schemas.py         # Pydantic request/response models
├── command_policy.py  # Basic command denylist
└── executor.py        # Runs commands with subprocess
```

## Security limitations and things to improve

The current safeguards are intentionally basic and must not be considered sufficient for running arbitrary model-generated commands.

- The blocklist checks only the command executable against a short list of destructive commands. It can miss dangerous commands, arguments, alternate executables, scripts, and indirect effects.
- Commands that pass the check are executed without a separate user confirmation step.
- `shell=False` avoids shell interpretation by this process, but it does **not** make an arbitrary executable or its arguments safe.
- The current `subprocess.run()` call does not set a command timeout.
- The client does not enforce a strict allow-list of approved commands or isolate execution in a sandbox.

Before using this beyond a disposable environment, prioritise an allow-list, explicit human approval for every command, execution timeouts, environment restrictions, and container/VM isolation.

## Current status

This is an early-stage project. The model API is expected to be developed or hosted separately, and the command policy needs stronger controls before this can be considered safe for regular system administration.

## Author

**Nayab Gauhar**

- GitHub: [@Nayab-Gauhar](https://github.com/Nayab-Gauhar)
- Repository: [linux-assistant-agent](https://github.com/Nayab-Gauhar/linux-assistant-agent)
