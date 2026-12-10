# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, compaction, note-taking and just-in-time retrieval. Use for: deciding what an agent keeps in context. Primary source for O3.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window (system prompt, messages, tool definitions, the response). Use for: sizing a request.
- [OpenAI docs: Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
  Each request is stateless; resent history is billed as input. Use for: memory between calls and its cost.
- [Claude docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory files that persist between sessions; the application runs the file operations. Use for: designing saved notes.
- [Anthropic Engineering: "Contextual Retrieval"](https://anthropic.com/news/contextual-retrieval)
  How retrieval over chunks works, keyword versus embedding search, when to skip retrieval. Use for: searching the machine manuals.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/en/unit0/discord101)
  Course community with a questions channel and a showcase channel. Use for: getting a design critiqued.
