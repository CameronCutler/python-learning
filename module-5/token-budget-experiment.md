# Token Budget Calculator Experiment

## Experiment A: Short Context

I asked: “My name is Cameron. What is my name?”

The model answered that the name is **Cameron**. This worked because the name was repeated close to the question and occupied very little of the available context. Short, recent information is easy for an LLM to retain and retrieve during a conversation.

## Experiment B: Long Context

I began a new conversation context with five short paragraphs about a fictional city library launching a digital book-return system. The paragraphs covered public access, inventory tracking, accessibility, staff training, and a pilot project. I then asked about the first sentence.

The model was able to identify the topic only when the first sentence remained visible and unambiguous in the context. This is not a perfect retrieval guarantee: in a very long conversation, earlier information may become less influential or may be omitted when the model receives only part of the context. The experiment showed that context length does not make every detail equally easy to retrieve.

## Experiment C: Context Limits

When asked for a single-conversation token limit, the model should explain that the exact limit depends on the model or application; it cannot infer it from every interface. Context windows are measured in tokens, not words, and include instructions, previous messages, uploaded files, and generated responses.

For a 200-page book, the model should not assume that an entire book fits in one context window. It could read and summarize the whole book only if the text fit within the configured limit or if the application provided chunking and summarized the sections before combining them.

## Experiment D: No Memory Between Sessions

After telling the model that my favorite color is blue, a new conversation with no prior session context should answer that it does not know or does not have access to that information. This occurs because chat memory is not automatically shared across separate sessions.

## What I Learned

LLMs process information from the current context, not from persistent personal memory. Recent short context is usually easy to retrieve, while long context can reduce reliability. Token limits affect both input and output, and 200-page documents often require chunking. Separate sessions do not automatically share earlier statements.