# Day 6 hLLM Alone - Large Language Models
**Link:** 
**Difficulty:** Easy | **Date:** 2026-12-12 | **Tags:** web, privesc
**Cheat sheet:** [Large language models](../cheatsheets/large-language-models.md)

## Summary
Find out how Large Language Models generate text, and use one yourself.
McSkidy is convinced a human did not write the phishing email that emptied Wareville. The personalisation was too precise, the volume too fast for any person. She wants to understand the machine behind it, and she needs your help to look under the hood.

## Learning Objectives
Explain how a large language model generates text
Define the concept of next-token prediction
Use an LLM for security research and email analysis

## Notes
### How LLMs Generate Text
Think about the autocomplete on your phone. You type "Happy" and it suggests "Christmas". You type "I hope you have a" and it suggests "wonderful" or "great".

Your phone is not reading your mind. It is making an educated guess based on which words tend to follow each other.

Large language models work the same way, but at a much larger scale. These models are trained on billions of sentences: which words tend to follow which other words, what a professional HR email sounds like, how a person signs off a company-wide announcement.

When the attacker fed each employee's name and job title into the model, it did not think or understand. It predicted.

Each word in the email was chosen because it was the most likely next word, given everything that came before it. The result sounded like it came from a real HR team because real HR emails are exactly what it learned from.

### Next-Token Prediction
The technical term for this is next-token prediction. A token is roughly one word, though short common words sometimes share a token and longer words may split into two or three.

The model reads everything in the message so far, then picks the single most probable next token. It adds that token to the message, reads everything again, and picks the next one. It repeats this process until the email is complete.

One step at a time. Over and over. That is the whole mechanism.

### The Transformer
Large language models are built on an architecture called the transformer. The one thing worth knowing about it at this stage is that, unlike older systems that read text word by word from left to right, the transformer reads the whole input at once.

It considers every word in relation to every other word simultaneously. That is what kept each phishing email coherent from opening to sign-off, with the employee's name, role, and manager consistent throughout.

Every modern AI chatbot you have used is built on a transformer-based large language model.


LLM's predict the probable 'next token'

## Lessons Learned
THM{lighthouse_secured!}

## Linked Sources
Cheatsheet - [Transformers, How LLM Works](../cheatsheets/large-language-models.md)
