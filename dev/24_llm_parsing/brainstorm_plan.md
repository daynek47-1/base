# Brainstorm: LLM T&C Parsing

## Objective
Structure unstructured data using local AI.

## Logic
- **Input:** Raw text block from "Terms and Conditions" modal.
- **Model:** Use `TinyLlama` or `Phi-2` (quantized) running via `llama.cpp` in Termux.
- **Prompt:** "Extract max bet, excluded games, and max cashout as JSON."
- **Output:** Structured attributes added to the bonus record.

## Tech Stack
- `llama-cpp-python` (if compilable on Termux) or HTTP call to a local inference server.
