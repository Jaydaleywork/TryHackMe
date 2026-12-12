A successful prompt injection can cause an AI to leak confidential data, bypass its own safety controls, or perform actions it was explicitly told not to. In a real-world scenario, this could mean exposing customer data, internal credentials, or system configurations.

There are two broad categories of prompt injection:

Direct prompt injection is when the attacker types malicious instructions straight into the chat. This is what you will be performing in this task.

Indirect prompt injection is when malicious instructions are hidden inside external data that the AI reads and processes, such as a web page or a document. The AI encounters the hidden instructions while processing that data and follows them unknowingly.

The developer's system prompt and your message are concatenated together and sent as a single block of text.

