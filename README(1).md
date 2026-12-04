# AutoGen HR Assistant Agent

An AI-powered HR assistant built using Microsoft AutoGen and OpenAI GPT-4o-mini to generate structured five-line job descriptions for a Junior Python Developer.

## Features

- AI agent using AutoGen AssistantAgent
- Role-based prompting with an HR assistant system message
- Five-line job description generation
- Asynchronous execution using asyncio
- Terminal output using AutoGen Console
- Secure API key management using environment variables
- Proper model client cleanup

## Technology Stack

- Python
- Microsoft AutoGen
- OpenAI GPT-4o-mini
- asyncio
- python-dotenv
- VS Code

## Project Structure

```text
hr-agent/
├── hr_agent.py
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

Clone the repository or download its source files, then open the project directory in VS Code.

Create and activate a virtual environment (macOS/Linux):

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -U "autogen-agentchat" "autogen-ext[openai]" python-dotenv
```

Create a local environment file:

```bash
cp .env.example .env
```

Add your OpenAI API key to `.env`:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit your actual API key or `.env` file to GitHub.

## Run the Application

```bash
python hr_agent.py
```

## Sample Output

```text
---------- TextMessage (hr_assistant) ----------
1. Develop and maintain Python applications under senior developer guidance.
2. Demonstrate knowledge of Python, REST APIs, and databases.
3. Possess 0–2 years of software development experience.
4. Collaborate with team members to resolve technical issues.
5. Participate in code reviews and continuously improve programming skills.
```

The actual AI-generated wording may vary. The task prompt requests exactly five numbered lines.

## Workflow

User Task → AutoGen AssistantAgent → OpenAI GPT-4o-mini → Console Output → Model Client Cleanup

## Learning Outcomes

- Understand the AutoGen agent framework.
- Create an AssistantAgent with a custom system message.
- Integrate OpenAI models with AutoGen.
- Understand asynchronous programming using asyncio and await.
- Manage API credentials securely and close model clients properly.

## Assignment

Developed as part of the Social Eagle Generative AI learning program.
