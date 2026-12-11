# Large Language Models

**Advent room:** [Day 6 - hLLM Alone](../advent-calendar-2026/day-6-hLLM-alone-LLMs.md)

A quick reference based on the room notes.

## How an LLM generates text

A large language model (LLM) generates text by predicting likely next tokens from the input and the text it has generated so far. A token is often a word or part of a word.

1. The model reads the prompt and the text generated so far.
2. It predicts a likely next token.
3. It adds that token and repeats the process.

This is called **next-token prediction**. It can produce fluent text without the model understanding the subject in the way a person does.

## Transformers

Modern LLMs commonly use the **transformer** architecture. Transformers use attention to relate different parts of the input to each other, helping the model produce contextually coherent text.

## Security use

- Use an LLM to help analyse suspicious messages, but verify claims and links independently.
- Treat model output as a suggestion, not proof: models can produce inaccurate or invented details.
- Do not paste passwords, tokens, private data, or sensitive work material into a service unless it is approved for that data.
