# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Why context is limited, context rot, just-in-time retrieval, compaction and note-taking. Use for: deciding what goes in the context.
- [Docs: Context windows (Claude)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows each turn, what happens on overflow. Use for: limits and cost.
- [Docs: Glossary (Claude)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window and retrieval augmented generation (RAG). Use for: terms.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one conversation) versus long-term (across conversations) memory. Use for: what to save between sessions.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/latest)
  Practitioners discussing agent memory design. Use for: critique of a memory plan.
