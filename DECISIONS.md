# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

I think the round 2 was the best, editing teach skill.
Before:
"
Which of these systems is an agent?
a) A script that always searches the manuals, then has a model summarize the results
b) A script that has a model draft, check, then rewrite every answer, in that order
c) A program that lets a model pick each next tool until the model decides it's done
d) A script that sends a model one long prompt spelling out every rule to follow
"
After
"
What makes a system an agent rather than a workflow?
a) The model, not the code, runs each tool
b) The model, not the code, chooses each next step
c) The model is called several times, not once
d) The model is given tools, not only text
"

it went from being too easy, to actually having some difficulty, since the first part was actually just too easy to answer by trial by elimination.
---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

i think reviewers on lesson was nice it caught some things i didnt like (ex. It removed the mix-up boxes and added part-by-part explanations), but grade costed a lot for only shortening the model's responses.
grade costed 500k extra tokens than before, a 2.7x increase, and lesson costed 155k more tokens than before, only a 1.2x increase.
one thing lesson caught was, as mentioned before, the mix-up boxes that i didnt like, it replaced it with part-by-part explanations.
one thing that grade caught was in s2
- "Work on what your program must handle around the model: running the tools, describing them, and stopping the loop."
  → "Work on how your program should stop an agent that is stuck repeating itself. Next step: what should your program report when the agent hits its step limit?"

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

yeah the lesson got better, but tokens increased about 900k, so 2.1x. total price only increased by .32 cents though, but that is still a fair price to pay per each lesson. I don't think this would be worth it in the long run.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

all the components in final were kept, nothing was really dropped.
keeping the grade reviewer probably didn't pay off, since tokens went from 287k to 780k, which is 2.7x, and the verdict and misconception score stayed at 1.00, so its effectively useless. I expected it to hold feedback explanations to only one sentence, but it doesn't seem to work. at the end, i kept it in final anyways.
---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

prediction: removing lesson-planner. i suspect it will revert to having the stuff i dont like, such as the mix-ups part or the length itself being too long.
result: the lesson didnt get longer, it still landed in my range, and removing the planner didnt save tokens, it somehow used more.
One run lets me claim that only this run without the planner was not longer and not costlier per run than i expected, it can't separate the planner's effects from different runs, with only one run.
---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

- teach: 1 to 1
- quiz: final 2, c0-baseline 0
- grade: final 19, c0-baseline 5
- tutor: final 12, c0-baseline 0

Some of the grade ones had just oneliners from the final, which i really didn't like. the rest was good, i liked the shorter concice outputs of final.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

final won only on teach facts (0.92 against 0.83) and everything else was aboout equal.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

I agreed with 8/10 items, but 1 of them had the an explanation i thought was satisfactory, but the judge said that it "never says the storage is outside the model in a concrete way, such as a file or database," which i thought wasn't as important as the idea itself.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

No stretch.
