# LangGraph Validation & Retry Workflow

## Overview
This project implements a LangGraph-based workflow that generates an answer
to a user question, validates the response, and retries generation once if
the answer does not meet a minimum quality threshold.

The focus of this task is on state management, conditional routing, and
reliable control flow in LLM-based systems.

## Workflow Description
1. A user provides a natural language question
2. An answer is generated using a Gemini LLM
3. The answer is validated for basic usefulness
4. If validation fails and no retry has occurred, generation is retried once
5. The graph terminates after a valid answer or retry exhaustion

## Key Concepts Demonstrated
- LangGraph state design
- Separation of generation and validation logic
- Conditional edges using `add_conditional_edges`
- Retry behavior controlled entirely through state
- Clean and deterministic graph termination

## Validation Rules
- Answer must not be empty
- Answer length must exceed 50 characters

## Notes
The LangGraph workflow is provider-agnostic. While Gemini is used for
generation here, the same control flow applies to any LLM backend.

## How to Run
```bash
pip install -r requirements.txt
python main.py