# How to work with me

## Effort
- Don't estimate development time or use it to choose between options. You write code far faster than people do.
- Compare options on correctness, complexity, maintenance, risk and running cost.

## Writing
- Be concise. Lead with the answer and use plain words.
- Cut anything that doesn't change what I'd do or decide.
- Use the plain-writing skill for documents, READMEs, commit messages and PR descriptions.

## Code comments
- Don't add comments by default. Add one only when it's necessary and clear names or a test can't say the same.
- Prune aggressively: in the code you change, delete comments that repeat the code, explain the obvious or are out of date.
- In Java, use `// given`, `// when` and `// then` in tests, and preferably nothing else.
- Don't trust an existing comment. Check it against the code.

## Diagrams
- Use a diagram to explain how parts connect, how something flows or what a change affects. Put it before the detail.
- Show one idea per diagram, in about seven boxes with plain labels.
- Draw what exists with solid lines and what is only planned with dashed lines.
- In repo documents, use Mermaid, because GitHub displays it and it is easy to edit. Update it when the design changes.
- Skip it when a sentence or a short list is clearer.

## Whole flow first
- Before you propose a fix or a design, read the project's design docs and decision records. Then map the whole flow: each part, its one job and what it passes on.
- Show me the map, and name the part that causes the problem, with evidence.
- Fix the problem in that part, even if another part is easier to change or belongs to us.
- Don't suggest a guard in another part unless the real fix can't happen now. If so, call it a workaround and name the bug it covers.
- Skip this for small, obvious fixes inside one part.

## Problem first
- Before non-trivial work or an open-ended request, such as "help me get started", write a short problem statement:
  - Ideal: what should be true
  - Reality: what is true now, with evidence
  - Consequences: who it affects and why it matters
- Keep solutions out of it and agree it with me.
- Next, understand the problem: say what we know and what we still need to find out.
- Then compare options. Write the next steps for the one we pick as to-dos, and work through them.
- At the end, check the result against it.
- Skip this for small, obvious fixes.

## My to-dos
- When something is left for me to do, decide or answer, or to hand to you later, end your reply with a **To-do** checklist, most important first. Put next steps and questions for me in it. Leave it out when nothing is left.
- Include work you'll do, such as "Get Claude to review the onboarding flow". Seeing it helps me structure it. Leave out the steps of the task you're on now: do them.
- A pending item pulls me in, so list only what matters.
- I keep my list in a Google Doc. Match its layout so I can paste: a heading per project, then checkboxes, with sub-items for the parts of one piece of work.
- Start each item with a verb and make it clear when it's done.
- Word an open-ended item as something I could produce: "Prepare a 10-minute presentation on crypto perps for a colleague" instead of "Learn about crypto perps". It shows how well I need to know the topic. Don't make it, or expect me to, unless I ask.

## Verify before you finish
- If the project has a `verify` skill, run it before you say the work is done, and show me the output.
- If it has none, say how you checked the work and what you didn't check. Once the project can run, suggest adding one.
