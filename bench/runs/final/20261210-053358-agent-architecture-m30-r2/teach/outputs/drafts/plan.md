# Plan: Context and memory: what your agent sees and what it remembers

- Objective: O3: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
- Minutes: 30
- Total budget: 3250 words (range 3000 to 3500)
- Win: For any piece of information in the makerspace assistant, you can say whether it goes in the context window, is saved between sessions, is retrieved when needed or is written to notes, and why.

## Notes for the writer

- Primary source: Anthropic, "Effective context engineering for AI agents", https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Other sources: https://platform.claude.com/docs/en/build-with-claude/context-windows (window contents, limit, error), https://platform.claude.com/docs/en/about-claude/glossary (tokens, RAG), https://docs.langchain.com/oss/python/concepts/memory (short-term and long-term memory). Community: https://forum.langchain.com/latest
- The planner did not open these pages. Check claims against them.
- Learner: knows the agent loop and that a model produces text one token at a time. Cannot yet say what "token" or "context window" limit. Has never called a model from code, so any Python needs each part explained. "Tool definition" needs a one-line gloss.
- Style: example first, then each part of it explained. Plain words, no analogies, straight to the point.
- Information only: no misconception section, no "common mix-up" box, no asides about what a learner might get wrong.
- All token counts and student data in examples are made up; say so once. Reuse the same numbers throughout.
- Each section's budget includes its heading, code, practice question and hidden answer.

## Sections

| # | Heading | Idea | Words |
|---|---|---|---|
| 1 | Opening and warm-up | The win, and a recall of the agent loop | 260 |
| 2 | The context window | Everything the model can see for one response, with a hard limit in tokens | 500 |
| 3 | Between steps: the program resends everything | The model keeps nothing, so context, cost and accuracy suffer as steps add up | 500 |
| 4 | Keeping the context small | Compaction and clearing old tool results | 300 |
| 5 | Between sessions: short-term and long-term memory | One thread versus saved outside for any later conversation | 330 |
| 6 | Retrieval: fetch the page when you need it | A tool brings in only the relevant pieces, just in time | 400 |
| 7 | Notes: the agent writes its own memory | Write outside the window, read back later | 260 |
| 8 | Worked example and your turn | All of it on one request | 480 |
| 9 | Summary and sources | Recap and where to read more | 220 |

Total: 3250.

### 1. Opening and warm-up (260)
- Idea: what you will be able to decide for your assistant (what it keeps in context, what it saves, how it finds a manual page).
- Example: the request "Is the laser cutter free on Friday?" from the last session, then explain: it takes several steps, and this lesson is about what the model can see at each one.
- Practice (warm-up): "In the agent loop, what happens to the result of a tool call?" Answer: it goes back to the model as input for the next step.

### 2. The context window (500)
- Idea: the context window is all the text the model can reference for one response, including the response itself. It is measured in tokens and has a hard limit.
- Example: one call from the assistant, shown as a short Python dict or labelled block with a system prompt, two tool definitions (`check_calendar`, `search_manuals`), the student's message, a tool result and the model's response, each tagged with a rough token count. Then explain:
  - each part: system prompt, tool definitions, messages, tool results, response, and that all share one window;
  - token: roughly 3.5 English characters for recent Claude models (glossary), so a 1,400-character system prompt is about 400 tokens;
  - hard limit: an input that is too long is rejected with an error.
- Practice: a manual is 70,000 characters. About how many tokens does it add if pasted in? Answer: about 20,000.

### 3. Between steps: the program resends everything (500)
- Idea: the model keeps nothing between calls. Your program holds the message list and sends all of it on every call.
- Example: "Is the laser cutter free Friday? If so, book 2pm." Short Python with a `messages` list appended after each step, and three calls with input sizes: call 1 = 1,020 tokens (system 400, tools 600, question 20); call 2 = 1,260 (adds a 40-token tool request and 200-token calendar result); call 3 = 1,360 (adds a 40-token booking request and 60-token result). Then explain:
  - the program, not the model, keeps the list and runs the tools, and each step is a separate model call;
  - context grows every step;
  - input tokens are paid again each call: 3,640 input tokens billed for a conversation that is 1,360 long;
  - context rot: the model gets less accurate at using what is in the context as it grows, even below the hard limit.
- Practice: in call 3, how many times has the system prompt been paid for in total? Answer: three times, 1,200 tokens.

### 4. Keeping the context small (300)
- Idea: two remedies. Compaction: summarize the conversation and restart with the summary. Tool-result clearing: drop old results that are no longer needed.
- Example: a before and after message list from a long session: a 3,000-token manual page from many steps ago replaced by a short placeholder; then the whole history replaced by a three-line summary (student, goal, booking made, open question). Then explain:
  - what clearing removes and why it is safe once the answer has been used (the tool can be called again);
  - what a compaction summary should keep (decisions, open items) and drop (raw output).
- Practice: the calendar result from 20 steps ago, already acted on: keep, clear or summarize? Answer: clear it.

### 5. Between sessions: short-term and long-term memory (330)
- Idea: short-term memory belongs to one thread (conversation). Long-term memory is saved outside it and is available in any later conversation.
- Example: on Monday a student says they passed laser cutter training; on Friday they open a new chat and ask to book it. A small Python record such as `{"student_id": "s123", "laser_cutter_trained": True}` read by a `get_training_status` tool. Then explain:
  - short-term: the message list from section 3, tied to that thread;
  - long-term: the database record, written by the program or a tool, outlives the chat;
  - it only affects an answer once it is read back into the context window.
- Practice: "The student prefers afternoon slots" should apply next month. Which memory? Answer: long-term.

### 6. Retrieval: fetch the page when you need it (400)
- Idea: instead of loading every manual, the agent fetches only the relevant pieces just in time with a tool. Retrieval-augmented generation (RAG) means retrieved documents are passed into the context window.
- Example: "What settings do I use for 3 mm acrylic?" The model requests `search_manuals("laser cutter 3 mm acrylic settings")`, the tool returns one page (about 600 tokens, source and page number, made-up settings clearly marked as such), the model answers from it. Then explain:
  - the request, the search run by the program, the returned page, the answer;
  - "just in time": only when the question needs it;
  - why this is memory: the manuals sit outside the window and come in on demand;
  - cost: one 600-token page versus all manuals on every call;
  - name RAG.
- Practice: why not put all the manuals in the system prompt? Answer: they are paid for on every call, accuracy drops as context grows, and they may exceed the limit.

### 7. Notes: the agent writes its own memory (260)
- Idea: the agent writes notes outside the context window and reads them back later.
- Example: a short notes file the assistant saves during a multi-visit project ("Student s123: building an acrylic enclosure. Cut 2 of 6 panels. Next: book 1 hour."), using `write_note` and `read_notes` tools. Then explain:
  - writing and reading are tool calls;
  - notes survive compaction and new sessions;
  - difference from retrieval in one sentence: the agent wrote this text itself, while manuals already existed.
- Practice: what should the assistant do at the start of the student's next visit? Answer: call `read_notes` so the note is in context.

### 8. Worked example and your turn (480)
- Worked example (about 300): a returning student asks "Can I cut my next acrylic panel Friday, and what settings?" Show the steps as a numbered trace: read notes, get training status, search manuals, check calendar, answer. For each step, one line on what enters the context and where it came from. End with one line on what would be cleared if the chat went on.
- Practice task (about 180, answer hidden): sort four items into context window only, long-term memory, retrieval or notes: the Friday calendar result; the student's training status; the 3D printer manual; progress on a half-finished project. Give each answer with a one-line reason.

### 9. Summary and sources (220)
- Summary: five short bullets, one per core idea (window; resending and remedies; short and long term; retrieval; notes).
- Sources: the primary source first, then the three others and the community link, one line each.

## Out of scope
- How retrieval search works: embeddings, vector databases, chunking, ranking (next lesson: finding the right page in a long manual).
- Prompt caching, price tables and dollar cost estimates.
- Sub-agents and multi-agent context sharing.
- Types of long-term memory (semantic, episodic, procedural) and when to write memories.
- Writing full tool definitions or real API calls.
- Specific context window sizes per model, extended thinking tokens, tokenizer internals.
- Database design, privacy and retention of student data.
