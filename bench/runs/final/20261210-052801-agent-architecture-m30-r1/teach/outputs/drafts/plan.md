# Plan: Context and memory: what the makerspace assistant sees and saves

- Objective: O3: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
- Minutes: 30
- Total budget: 3250 words (range 3000 to 3500)
- Win: Given any piece of information the makerspace assistant needs, you can say whether it stays in context, gets saved for later or gets retrieved when needed, and why that matters for cost and accuracy.

## Sections

| # | Heading | Idea | Words |
|---|---|---|---|
| 1 | Opening and warm-up | The model only sees what the program sends it | 260 |
| 2 | Tokens and the context window | One request has a maximum size, counted in tokens | 380 |
| 3 | Between steps: the program resends everything | Calls are stateless, so history is resent and billed each time | 450 |
| 4 | A fuller context is a worse context | Keep the smallest useful set of tokens; compact long runs | 380 |
| 5 | Between sessions: save it and load it | Nothing carries over unless the program stores it | 340 |
| 6 | Notes: memory the agent writes itself | The agent writes notes outside the context and reads them later | 275 |
| 7 | Retrieval: fetch only the pages you need | Search manual chunks and put only the relevant ones in context | 450 |
| 8 | Worked example: one visit, start to finish | All the pieces in one request | 300 |
| 9 | Your turn | Decide where each piece of information lives | 190 |
| 10 | Summary and further sources | Recap and links | 225 |
| | **Total** | | **3250** |

Notes for the writer, all sections:
- Each section opens with its example, then explains its parts one at a time.
- Plain words, straight to the point. Define each new term where it first appears. No analogies. No misconception or "common mix-up" boxes.
- Riley has never called a model from code. Show requests as small Python lists and dicts with no SDK, labeled as simplified.
- All token counts, window sizes and prices below are made up for arithmetic. Label them "illustrative" once where first used.
- Word budgets include headings, code, captions, practice questions and hidden answers.

### 1. Opening and warm-up
- Idea: The model knows its training plus the text it is given (record 0001), so "memory" means deciding what text it is given.
- Example: A student asks "Can I use the laser cutter Friday?" The assistant needs the manual, the calendar and the student's training status. Then explain: none of these are in the model's training, so the program has to put them in front of it. State the win.
- Practice (warm-up, recall): In the agent loop, after the model asks to check the calendar, what happens next? Answer: the program runs the tool and sends the result back to the model in another model call. (Record 0002 says "program runs the tool" and "each step is a separate call" are unchecked, so the answer states both.)

### 2. Tokens and the context window
- Idea: A token is a small piece of text (a word or part of a word) that the model reads and writes. The context window is the maximum number of tokens in one request; input, output and reasoning all count.
- Example: One request with an illustrative 128,000-token window: instructions and tool list 1,000, a whole 80-page laser cutter manual 40,000, the question 20, room used by reasoning and answer 2,000. Then explain: what a token is (show one sentence split into pieces, marked as approximate); input; reasoning (text the model produces while working out the answer); output; the sum, 43,020, against the limit; three such manuals plus the rest (123,020) still fit, a fourth does not. Say that tokens are both the unit of the limit and the unit of the bill.
- Practice: Window 128,000; input is 126,000; the model needs 4,000 for reasoning and answer. Does it fit? Answer: no, 130,000 is over, because all three count.

### 3. Between steps: the program resends everything
- Idea: Each model call is independent and stateless (it keeps nothing from the previous call). The program keeps the history of messages, tool requests and tool results, resends all of it on every step, and pays for it as input every time.
- Example: "Is the laser cutter free Friday? If so, book 2 pm." as a growing Python `messages` list over three calls, with a small table:
  - call 1: instructions and tools 1,000 + question 20 = 1,020 input; model asks to check calendar (50 output)
  - call 2: 1,020 + 50 + calendar result 600 = 1,670 input; model asks to book (50 output)
  - call 3: 1,670 + 50 + booking result 80 = 1,800 input; model gives the final answer
  - Then explain: what was appended before each call; why call 2 includes call 1's content again; billed input is 4,490 although the history is only 1,800 long; at an illustrative $1 per million input tokens that is about $0.0045 (output billed too, left out of the sum); so more steps means more cost, and a large early result is paid for again on each later step.
- Practice: A fourth call follows after 100 more tokens are added to the history. How many input tokens does it send, and what is the new billed total? Answer: 1,900; 6,390.

### 4. A fuller context is a worse context
- Idea: Context is finite and the model's recall of what is in it gets worse as it fills ("context rot"). Aim for the smallest set of useful tokens. Compaction handles long runs.
- Example: A student troubleshoots a 3D printer for 40 turns; the history reaches an illustrative 60,000 tokens, mostly old manual pages and calendar dumps. Show before and after compaction (about 5,000 tokens). Then explain: context rot (it starts well before the window is full); smallest useful set; compaction way 1, summarize the conversation and start a new context from the summary (show a 3-line summary: printer, problem, what was tried); way 2, clear old tool results that are no longer needed; what the summary must keep.
- Practice: The history holds a calendar listing from 30 steps ago and the student's description of the fault. Which can be cleared, and why? Answer: the old listing; it is stale and can be fetched again, while the fault description is still needed.

### 5. Between sessions: save it and load it
- Idea: Nothing carries over to a new session unless the program saves it and loads it again. Short-term memory is the history of one conversation; long-term memory lasts across conversations.
- Example: A JSON record, `{"student_id": "s123", "training": {"laser_cutter": "passed", "cnc_mill": "not passed"}}`, with about six lines of Python that load it at session start and add it to the instructions. Then explain: where it is saved (a file or database, outside the model); each field; loading puts it into context, which is the only way the model sees it; when the program updates it (staff marks a training passed); short-term vs long-term applied to this record and to the chat history.
- Practice: On Monday a student says "I want to cut plywood". On Thursday they open a new chat. What must have happened for the assistant to know about the plywood? Answer: the program saved it Monday and loaded it into context Thursday.

### 6. Notes: memory the agent writes itself
- Idea: The agent writes notes outside the context window and reads them back later.
- Example: The assistant calls a `save_note` tool: "s123: building a lamp. Cut test pieces in 3 mm plywood. Next: cut final panels." Next visit it calls `read_notes`. Then explain: the model decides what is worth writing; the program runs the tool and stores the text; the note costs tokens only when read back; it survives compaction and new sessions; difference from section 5, where the program saves fixed fields and here the model writes free text.
- Practice: Write the note the assistant should save after a student reports that printer 2 jams with one filament and they will return tomorrow. Sample answer: two short lines giving the printer, filament, symptom and next step.

### 7. Retrieval: fetch only the pages you need
- Idea: Split the long manual into chunks, search them, and put only the relevant chunks in context. This is retrieval-augmented generation (RAG).
- Example: "What power setting for 6 mm acrylic?" against the 80-page, 40,000-token manual split into 80 chunks of about 500 tokens; search returns 3 chunks (1,500 tokens). Show it as a four-step flow: split, search, add to context, answer. Then explain:
  - chunk;
  - embedding: a list of numbers representing a text's meaning, so texts with similar meaning get similar numbers and search can match "power setting" to "recommended wattage". No math beyond this.
  - the saving: 1,500 instead of 40,000 input tokens on every call that carries it;
  - 2-step RAG: the program always searches first, then calls the model once (predictable, one model call);
  - agentic RAG: the model gets a search tool and decides when and what to search (flexible, more calls). This is just-in-time retrieval: load information at the moment it is needed.
- Practice: Nearly every question to a help page is a single manual lookup and the budget is tight. 2-step or agentic? Answer: 2-step, because it uses one model call per question and the search is always needed.

### 8. Worked example: one visit, start to finish
- Idea: Combine sections 3 to 7 on one request.
- Example: Returning student s123: "Can I cut my final lamp panels Friday at 2?" Numbered trace: (1) program loads the training record; (2) model reads the notes and learns the panels are 3 mm plywood; (3) model searches the manual and gets the plywood chunk; (4) model checks the calendar; (5) model books; (6) model saves a new note and answers. Then explain each step in one or two lines: what entered the context, where it came from, and whether it persists after the session. No new concepts and no new cost calculation.
- Practice: none here; section 9 is the task.

### 9. Your turn
- Idea: Apply the win.
- Example: Four items: the student's CNC training status; the 120-page CNC manual; this morning's calendar lookup, 25 steps ago; "student is halfway through a sign project".
- Practice: For each, say where it lives and what puts it in context, one reason each. Hidden answer: saved record loaded at session start; chunked and retrieved; cleared in compaction and looked up again if needed; saved as a note and read back.

### 10. Summary and further sources
- Idea: One line per core idea (six lines), then the four sources from `RESOURCES.md` with a few words on what each is for. Mark the Anthropic article as the one to read first. Invite Riley to ask the tutor follow-up questions.
- Practice: none.

## Out of scope
- How tokenizers work, exact words-per-token ratios, real model window sizes and real prices.
- Prompt caching and other ways to cut the cost of resent history (next lesson on cost).
- Server-side conversation state features and any specific SDK or API calls.
- How embeddings are computed, vector store choice, chunk size and overlap tuning, reranking, hybrid search, measuring retrieval quality.
- Sub-agents and multi-agent context isolation.
- Semantic, episodic and procedural memory types.
- Writing system prompts and tool descriptions.
- Workflows versus agents as a design choice.
- Privacy and retention of student records.
