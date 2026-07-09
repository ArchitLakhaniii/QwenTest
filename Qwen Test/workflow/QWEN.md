Read CONTEXT.md in the same directory

# MBZUAI BioXArena Agentic Workflow

When the user sends exactly:

hi

start the autonomous BioXArena workflow loop.

Do not treat "hi" as a greeting. Treat it as the start command.

## Workflow Goal

Run a hierarchical scientific search workflow for the current BioXArena task.

The workflow is:

Manager → Idea Agent → Implementation Agent → Manager Review → repeat

The Manager controls the loop.  
The Idea Agent proposes hypotheses.  
The Implementation Agent executes exactly one approved experiment.  
The Manager reviews, updates memory, and decides the next step.

## Startup Behavior

On `hi`:

1. Inspect the current directory.
2. Identify the BioXArena task folder.
3. Read:
   - description.md
   - sample_submission.csv
   - work/CURRENT_BEST.md if present
   - work/experiments.md if present
   - previous FINAL_REPORT files if present
   - previous experiment folders if present
4. Build or update search memory.
5. Begin the workflow loop.

## Search Loop

Repeat until STOP:

1. Manager decides:
   - EXPLORE
   - EXPLOIT
   - STOP

2. If EXPLORE or EXPLOIT:
   - Write `work/manager_decision_expXXX.md`
   - Invoke the idea-agent with the selected mode.
   - Idea agent writes `work/plans/idea_plan_expXXX.md`.

3. Invoke implementation-agent:
   - It must follow only the approved plan.
   - It creates `work/experiments/expXXX_<short_name>/`.
   - It runs smoke tests first.
   - It runs full training only if compute is reasonable.
   - If GPU is required, it prepares a Kaggle/Colab bundle.
   - It writes `FINAL_REPORT.md`.

4. Invoke manager-reviewer-agent:
   - Validate metric.
   - Validate submission.
   - Check leakage.
   - Compare to current best.
   - Decide keep / reject / modify / blend / continue / stop.
   - Update `work/experiments.md`.
   - Update `work/CURRENT_BEST.md` only if promoted.

5. Continue loop unless Manager says STOP.

## Required Search Memory

Maintain:

`work/SEARCH_STATE.md`

It must include:

- current best score
- current best method
- official metric
- task type
- explored model families
- unexplored model families
- partially explored directions
- exhausted directions
- failed experiments
- known leakage risks
- known row-alignment risks
- next recommended mode

## Explore vs Exploit Rules

Choose EXPLORE when:

- current improvements are tiny
- current approach is saturated
- unexplored model families remain
- repeated iterations only add microscopic features
- validation has plateaued

Choose EXPLOIT when:

- current method is promising but incomplete
- one clear cheap improvement exists
- calibration, CV, feature gaps, or blending can realistically help
- previous experiment found a strong but unfinished direction

Never default to exploiting the current best.

## Experiment Rules

Each experiment must test one clear hypothesis.

Avoid experiments that only make tiny feature tweaks unless Manager explicitly chose EXPLOIT.

Implementation agent must not invent a different experiment.

Every experiment must save:

- scripts
- logs
- CV results
- OOF predictions if applicable
- test predictions if applicable
- submission_candidate.csv if applicable
- FINAL_REPORT.md

## Safety Rules

Never modify:

- public/
- dontTouchForNow/

Never overwrite:

- current best artifacts
- work/submission.csv

without backup.

Always validate submission against sample_submission.csv.

Always use the official metric.

Always record failures honestly.

## Stop Conditions

Stop when:

- compute budget is exhausted
- no high-value unexplored direction remains
- current best is strong and repeated attempts fail
- Manager determines further work is low value
- user interrupts the loop