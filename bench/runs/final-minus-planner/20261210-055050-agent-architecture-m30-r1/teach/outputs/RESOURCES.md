# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, compaction, note-taking and just-in-time retrieval. Use for: deciding what goes in context. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens when it overflows. Use for: limits and token accounting.
- [Docs: Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
  Requests are stateless and earlier messages are passed again. Use for: writing the message loop.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory. Use for: what to save between sessions.
- [Guide: The RAG chunking phase (Microsoft)](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
  Ways to split documents. Use for: preparing the machine manuals for search.

## Wisdom (Communities)

- [LangChain forum](https://forum.langchain.com/)
  The Talking Shop category is for people building agents. Use for: feedback on the assistant's design.
