# Algebraic Maths Agent

A simple AI agent built with Google Agent Development Kit (ADK) that helps answer algebra-related questions.

## Overview

This project creates a lightweight conversational agent named `root_agent` that can respond to algebraic mathematics queries. It is designed as a starting point for building more advanced math-focused assistants.

## Features

- Responds to algebra-related questions
- Built using Google ADK
- Easy to extend with additional capabilities
- Includes a simple project structure for quick experimentation

## Project Structure

```text
my_first_agent/
├── __init__.py
├── agent.py
├── .env
└── README.md
```

## Requirements

Make sure you have Python installed.

Install the required package:

```bash
pip install google-adk
```

## Configuration

Create a `.env` file in the project root and add your Google AI credentials or configuration required by your ADK setup.

Example:

```env
GOOGLE_API_KEY=your_api_key_here
```

> Keep your `.env` file private and do not commit it to GitHub.

## Running the Agent

The agent is defined in `agent.py` and can be used as part of an ADK-based application.

To start exploring or integrating it, run your ADK app from the project directory.

## Example Agent Definition

The current agent is configured as:

- Name: `root_agent`
- Model: `gemini-2.5-flash`
- Purpose: Helpful algebra mathematics assistant

## Notes

This project is a beginner-friendly example of building an AI agent with ADK. You can expand it by adding:

- more advanced math problem solving
- step-by-step explanations
- support for multiple subjects
- custom tool integrations

## License

This project is for educational and personal use.
