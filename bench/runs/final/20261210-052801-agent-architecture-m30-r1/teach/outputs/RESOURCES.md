# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  What goes in context, context rot, compaction, note-taking and just-in-time retrieval. Use for: deciding what an agent keeps in its context. Primary source for O3.
- [Docs: "Conversation state" (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  Requests are stateless, history is resent, what counts against the context window and is billed. Use for: tokens, limits and cost.
- [Docs: "Memory overview" (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one conversation) versus long-term (across sessions) memory, with a store example. Use for: what to save between sessions.
- [Docs: "Retrieval" (LangChain)](https://docs.langchain.com/oss/python/langchain/retrieval)
  Chunks, embeddings, vector stores, 2-step versus agentic RAG. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- [r/AI_Agents](https://thehiveindex.com/communities/r-ai-agents/) (directory page for the subreddit)
  People sharing agent projects. Use for: feedback on a memory design for the makerspace assistant.
