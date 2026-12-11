# Socratic practice

Use this mode when a learner wants to work out an answer through questions. “Quiz me once” needs one prompt and feedback. An ongoing request such as “drill me until I can debug joins independently” calls for placement, practice, review and a final demonstration. The learner can change the difficulty, ask for a hint or explanation, or end the drill at any point.

## Start with one real question

For a broad goal, identify a handful of observable subskills and choose one branch with the learner. Use past work to select a starting point. For a new, broad journey, three to five diagnostic questions of increasing difficulty can place the learner. Ask them in separate turns and stop once you know what to teach next. Leave other subskills unassessed.

For example, if a learner wants to understand why a database join produces more rows than expected, start here.

> One order has customer ID 7. Two rows in the customers table both have ID 7. If you inner-join on that ID, how many result rows come from this order?

End the turn there. On the next turn, a learner who predicts one row might sketch which pairs satisfy the join condition. A learner who predicts two can try a changed case where a key has no match. Their reasoning determines the next question.

## Respond to the attempt

- Ask for one prediction, explanation, counterexample or application per turn. Give the learner time to answer before revealing a cue. When a correct answer could be a guess, ask for the reasoning or test a boundary case.
- For a partial answer, identify the part that works and narrow the question to the point of uncertainty. If a prerequisite is missing or the learner is stuck, show a short worked step and try a fresh case. Count any hint or worked step as assistance on that attempt.
- “Just tell me” gets the answer and reasoning immediately. Resume questioning on the next item if the learner still wants practice. “Harder” or “easier” changes the next case. For practical skills, inspect the submitted work or actual output when available.

## Show progress by subskill

For an ongoing drill, show a compact map after placement, when a level changes, or when the learner asks. One row per skill is enough. Include its current level, a short reason or linked evidence, and the next check. Use **untested** wherever evidence is missing. The optional 0–5 scale describes the kind of performance seen.

| Level | What supports the placement |
| --- | --- |
| 0 | The learner explicitly reports the idea is unfamiliar. Label this as self-reported. |
| 1 | Recognizes the idea or reports prior exposure. Label the source. |
| 2 | Can trace a supplied example and account for its steps. |
| 3 | Can solve a changed example with a cue or other help. |
| 4 | Solves fresh cases independently and can explain the reasoning. |
| 5 | Explains it clearly enough to teach someone else and handles an unfamiliar edge case independently. |

For levels 4 and 5, look for at least two separate independent checks, including one retrieval attempt without a method cue after intervening work or a break. Record a single success as evidence while confirmation is pending. Use the learner’s actual words, work and help received to make the placement. Keep confidence separate. Agree on a per-skill target that fits the task. Level 4 fits independent use and level 5 fits a teach-back goal. Domain-specific performance criteria still apply.

## Review, finish and resume

Mix an earlier skill into later practice. After a missed review, record the new result, adjust the current placement if warranted, and revisit the specific gap. Keep the earlier evidence and its date. To finish an ongoing drill, use a fresh mixed assessment covering each agreed subskill plus one problem that requires choosing and combining them. Deliver one prompt at a time. Report what the learner demonstrated independently, any skill that still needs practice, and a later retention or transfer check.

At a save boundary, put the target and optional map in the existing journey’s `plan.md` and link actual assessment/evidence IDs from `progress.json`. The existing `practice.md` can record help used and the next review. Follow the [state contract](state.md) for saving and resuming. If the learner wants a portable text handoff, include the topic, targets, map with evidence and assistance, open misconceptions, and next question. Mark an export as unsaved when applicable. On receiving pasted notes, treat them as learner-supplied context, reconcile them with available journey files and use a fresh check for uncertain placements.

Adapted from Jane Street Group’s Socratic Tutor. The shared MIT license includes the upstream copyright notice. [Pinned source](https://github.com/janestreet/agent_skills/blob/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor/SKILL.md) · [License](../LICENSE)
