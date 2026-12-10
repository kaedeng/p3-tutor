# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  What to put in the context: context rot, compaction, notes, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, growth across turns, overflow. Use for: limits and cost questions.
- [Docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and sending history. Use for: the first time Riley calls a model from code.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window, RAG.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term versus long-term memory in agents.

## Wisdom (Communities)

- [LangChain forum](https://forum.langchain.com/latest.md)
  Builders discussing agents and memory. Use for: feedback on a design.

## Gaps

- No source yet on how to split and search long manuals well (chunking, search by meaning).
