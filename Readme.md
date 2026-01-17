# LangGraph Validation & Retry Workflow

## Overview
This project demonstrates a LangGraph-based workflow that generates an answer,
validates it against a minimum quality bar, and retries generation once if the
answer is insufficient.

The focus is on state management, conditional routing, and clean termination,
mirroring real-world AI system design.

## Workflow
1. User provides a question
2. Answer is generated
3. Answer is validated
4. If invalid and retry not used, generation is retried
5. Graph terminates after success or retry exhaustion

## Key Concepts
- Explicit state handling
- Node-based responsibility separation
- Conditional edges for control flow
- Retry logic without loops or recursion

## Notes
The LLM generation step is mocked to focus on LangGraph control flow.
The workflow is provider-agnostic and can be connected to any LLM once
API access is available.