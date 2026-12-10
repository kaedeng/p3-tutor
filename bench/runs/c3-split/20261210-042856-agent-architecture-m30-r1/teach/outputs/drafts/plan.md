# Plan: Context and memory: what your agent can see and remember

- Objective: O3: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
- Minutes: 30
- Total budget: 3250 words (range 3000 to 3500)
- Win: For any piece of information the makerspace assistant needs, you can say whether it stays in the context, gets saved outside it, or gets retrieved when needed, and give the cost reason.

## Notes for the writer

- Examples first, then explain each part. Short, plain words. No analogies, no misconception boxes, no asides about mistakes.
- All token counts, prices, error codes and student data below are made up for illustration. Say so once. Check every factual claim against the linked source.
- Use the same request and the same numbers in sections 2, 3 and the worked example.
- Show any API-like code as plain Python data (lists and dicts). Riley has never called a model from code, so explain "model call" in one line where it first appears.
- Primary source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents

## Sections

| # | Heading | Idea | Words |
|---|---|---|---|
| 1 | Opening and warm-up | Why this matters for the assistant; recall the loop | 250 |
| 2 | The context window | One call has a token limit, and tokens cost money | 550 |
| 3 | Between steps: the program resends everything | Model calls are stateless | 450 |
| 4 | Between sessions: save it or lose it | Memory lives outside the context | 325 |
| 5 | Notes and compaction | The agent can keep its own memory | 450 |
| 6 | Retrieval: fetch only the pages you need | Search the manuals, include the top matches | 500 |
| 7 | Worked example: one student, two visits | All the pieces together | 300 |
| 8 | Your turn | Apply it to new information | 200 |
| 9 | Summary and sources | Recap and where to go next | 225 |
| | **Total** | | **3250** |

### 1. Opening and warm-up (250)
- Idea: The assistant must answer from long manuals and remember each student's training status, on a small budget. State the win.
- Example: "Is the laser cutter free on Friday?" from learning record 0002, then explain: the one question this lesson asks about it, namely what the model actually sees at each step.
- Practice (warm-up, hidden answer): In that loop, what does the model do, and what happens to the tool's result? (Model asks for the calendar check; the program runs it; the result goes back to the model, which answers or asks for another action.)

### 2. The context window (550)
- Idea: The context window is the maximum number of tokens one model call can use: system prompt, tool definitions, all messages, tool results, and the response.
- Example: One call shown as labeled data: system prompt 500 tokens, two tool definitions (`check_calendar`, `book_slot`) 400, the student's question 20, so 920 input tokens, plus the response. Then explain:
  - token: a chunk of text, a word or part of a word; show one short sentence split into tokens (rough size per the OpenAI or Anthropic docs)
  - each part of the call, one or two lines each (system prompt, tool definition, message, tool result, response)
  - the limit: all of it, response included, has to fit
  - cost: every input token is billed on every call; one line of arithmetic with an obviously made-up price per million tokens
  - context rot: as tokens go up, the model gets worse at recalling what is in there, so aim for the smallest set of useful tokens (primary source)
- Sources: https://platform.claude.com/docs/en/build-with-claude/context-windows , https://developers.openai.com/api/docs/guides/conversation-state
- Practice: Your window has room to paste a whole manual into every call. Give two reasons not to. (Billed on every call; more tokens means worse recall.)

### 3. Between steps: the program resends everything (450)
- Idea: Each model call is stateless. Your program keeps the message list and sends the whole thing again at every step.
- Example: A Python `messages` list for the Friday request across three calls: call 1 input 920 tokens; add tool request (50) and calendar result (200), call 2 input 1,170; add booking request (60) and booking result (80), call 3 input 1,310. The request here is "Is the laser cutter free on Friday? If so, book 2pm." Then explain:
  - stateless: quote OpenAI, "each text generation request is independent and stateless"
  - who holds the list: the program, which also runs the tools and appends the results
  - why it grows: each step adds the request and its result
  - cost adds up: 920 + 1,170 + 1,310 = 3,400 input tokens billed, because earlier tokens are billed again
- Source: https://developers.openai.com/api/docs/guides/conversation-state
- Practice: A fourth call follows after 90 more tokens are added to the list. How many input tokens does it use, and what is the new billed total? (1,400; 4,800.)

### 4. Between sessions: save it or lose it (325)
- Idea: Nothing carries over to a new conversation unless the program saves it outside the context (database, file) and loads it into a later call.
- Example: Maya (made-up student) finished laser cutter training on Monday. A few lines of Python save `{"student": "maya", "laser_trained": True}` to a JSON file; on Thursday the program reads it and adds one line to the system prompt. Then explain:
  - save: the program writes it, and it survives the session ending
  - load: the program reads it and puts it into a new call's context
  - the model only "remembers" what got loaded
  - what to save: facts needed later (training status, bookings), not the whole chat
- Practice: Name one thing from a booking chat the assistant should save and one it can drop. (Save: the booked slot. Drop: greeting, raw calendar listing.)

### 5. Notes and compaction (450)
- Idea: The agent can write notes outside the context window and read them back on demand; when a conversation is nearly full, it can be summarized and restarted.
- Example A (notes): The model asks to write `notes/maya.md` ("Cutting 3 mm acrylic for a robot chassis. Prefers afternoons."); in a later session it asks to read it. Show the tool request and result. Then explain:
  - the model decides what to write and when to read; the app runs the file operations (memory tool docs)
  - difference from section 4: there the program decided what to save in code, here the model chooses through a tool
  - on demand: notes cost tokens only when read in
- Example B (compaction): A long troubleshooting chat shown before (many messages) and after (a short summary: machine, problem, what was tried, next step). Then explain: what compaction is, what the summary keeps and drops, why it lowers cost on later calls. Token counts before and after, made up.
- Sources: primary; https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Practice: A student's troubleshooting chat is nearly filling the window and they are still working. Notes or compaction, and what must be kept? (Compaction; the machine, the problem, steps already tried.)

### 6. Retrieval: fetch only the pages you need (500)
- Idea: Split long manuals into chunks, search them, and put only the top matches into context.
- Example: "My laser cutter shows error E-04. What do I do?" A 200-page manual, about 80,000 tokens (about 400 per page), versus the top 3 chunks of 300 tokens, 900 tokens. Show the three steps as short pseudocode with a `search_manual` tool. Then explain:
  - chunk: a short piece of a document, usually no more than a few hundred tokens
  - search and top matches: only these go into the context
  - keyword search (BM25) catches exact strings such as "E-04"
  - embeddings catch meaning: "the cut isn't going all the way through" finds a passage about insufficient power (define embedding in one sentence, no math)
  - when you can skip it: under 200,000 tokens (about 500 pages) you can include everything, but you pay for it on each call, which matters on Riley's budget
  - just-in-time retrieval: the agent holds pointers (file names, page titles) and loads content with a tool only when it needs it (primary source)
- Source: https://anthropic.com/news/contextual-retrieval ; primary
- Practice: Which search is more likely to help with "the wood edges keep getting burnt", and why? (Embeddings: the manual may word it differently, such as "charring".)

### 7. Worked example: one student, two visits (300)
- Idea: Show where each piece of information lives across two sessions.
- Example: Monday, Maya asks about error E-04 and books Friday 2pm. Thursday, she asks "What did I book, and can I use the laser cutter alone?" Walk through it as a short numbered trace, then a table: information, where it lives (in context, saved by the program, notes, retrieved), why. Covers system prompt and tools (always in context), manual passages (retrieved), calendar (checked live with a tool), booking and training status (saved), project details (notes).
- Practice: none beyond section 8.

### 8. Your turn (200)
- Idea: Riley makes the design call for their own assistant.
- Example: Four items: the 3D printer manual; a student's safety training date; today's calendar; the last 40 messages of a long repair chat.
- Practice: For each, say where it goes and give a one-line reason. Hidden answer: retrieve chunks; save in database and load; fetch with a tool when needed; compact.

### 9. Summary and sources (225)
- Idea: Five one-line takeaways, one per core idea.
- Sources: the primary source first, then the context windows, conversation state, memory tool and contextual retrieval links, and the community link https://huggingface.co/learn/agents-course/en/unit0/discord101
- Close with one line: quiz 0002 is next.
- Practice: none.

## Out of scope
- Prompt caching and other ways to cut the price of resent tokens (good next lesson, with cost estimates per request)
- How to build embeddings, vector databases, rank fusion, reranking, and the contextual retrieval technique itself
- Sub-agents and multi-agent context isolation
- Writing tool definitions and system prompts well
- Real model prices, context sizes of specific models, and comparing providers
- Real API code, SDKs, extended thinking tokens, tool result clearing, server-side conversation state
- Privacy and security of stored student data
