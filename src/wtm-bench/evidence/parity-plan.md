# Proposed parity plan — awaiting team confirmation

No model parity has run. Oracle replay and scripted transport checks are offline
validation, not parity measurements. Please confirm the following as one next-stage
plan, including the handling of the source issues, before any API-backed run.

## Scope and source issues

Keep all 150 public Level 5 tasks in the adapter. Two scatter-chart references
(`Backward_EnronFuse.2183`, `.2284`) score 0.8 against themselves under the pinned
native grader. Task `.1419` has seven input employees but an unrelated 1,505-record
reference pivot cache. These prevent the requested unmodified 150/150 oracle gate.
Task `.1322` has a prompt/reference grouping mismatch, and `.1682` omits a numeric
input parameter supplied by its reference. No grader patch or exclusion is proposed
as an already approved decision. Please direct whether upstream corrections should
be pursued or another explicitly documented scope should be used.

## Proposed fixed sample

Fifteen tasks, three per artifact stratum, selected by ascending numeric upstream
ID within each stratum after setting aside the five source-issue IDs above for this
proposed sample only. The full adapter excludes none. Artifact types include both
single-type and combined chart/pivot workbooks; this is a coverage sample, not a
random estimate of the full split. The team can revise the sample before freezing it.

| Stratum | Upstream IDs (all prefixed `Backward_EnronFuse.`) |
|---|---|
| Cell edits | 131, 187, 192 |
| Charts | 1329, 1334, 1335 |
| Conditional formatting | 1230, 1933, 2035 |
| Pivot tables | 1321, 1328, 1330 |
| Charts and pivot tables | 2171, 2172, 2938 |

Use three independent, uncached repeats per side: 15 × 3 × 2 = **90 task runs**.
Do not substitute the published WTM scores or these oracle results for either side.

## Agent, requests, and execution

Use the upstream WTM Python tool loop at commit
`83d45ae601f3241ac7246613c67b765e48f93c06` on both sides. This is a custom-agent
scenario. The adapter currently preserves its executor and has an executable replay
path; the live Harbor LLM bridge is **not implemented or validated yet**. After plan
approval, implement that bridge and compare its exact outgoing requests against the
native loop with a scripted transport before spending the team quota.

Match the original structured system/user messages from `prompt.json`, including
the original sheet context, rather than sending the concatenated generic Harbor
instruction as an additional system prompt. Match `EXCEL_TOOL`, tool-call parsing,
the native behavior of processing the first tool call in an assistant turn, executor
preprocessing, returned sheet state, and 60-second tool timeout. Keep the physical
working file `workbook.xlsx` and the user-facing `sheet.xlsx` alias consistent on
both sides. Both executors use the same pinned libraries and container base.

Proposed settings: 10 assistant turns, temperature 1.0, `no_think=false`, and a
4,096-token maximum per completion. The completion limit is a symmetric proposed
override of the native default, not a claim about published baseline settings.
Ask the team to designate one low-cost, tool-capable **exact model ID**, endpoint,
reasoning settings, and API quota. Freeze these values before the first model call.
Use the same retry policy, output limit, concurrency, and network policy on both
sides; log failed/retried requests and include their usage in the cost accounting.

At that output cap, the 90 formal runs allow at most 3,686,400 requested completion
tokens before input tokens and any retries. This is a token ceiling, not a dollar
estimate. The team must approve a monetary/token cap and supply the endpoint quota.
Use no personal API funds. Any preliminary model sanity checks require an explicit
additional allowance; they are not silently added to the 90 formal runs.

## Trace and metrics

Record structured requests/responses, tool arguments, actual execution success and
error/output, workbook hashes before and after execution, version pins, turn limits,
usage, retries, and elapsed time. Record execution history in the host-controlled
runner; do not trust a model-written success flag. Keep full workbook contexts and
traces private unless separately reviewed for publication.

Report both native metrics:

- `cell_grade`: workbook grade relative to the same initial and reference files,
  using the unchanged `scorer_v2.compute_reward(..., mode="values_only")`.
- `score`: the native rollout formula, including its execution-history gate and
  step reward, computed using the **same real tool statuses**. Harbor's generic
  workbook reward alone does not establish parity for this metric.

For each metric and side, first average the 15 task scores within each repeat, then
report the mean of the three repeat means ± sample SEM (`sample_sd / sqrt(3)`).
Publish all three repeat means and task-level results, completion/error rates, and
paired differences. Apply the current guide's overlap criterion to the mean ± SEM
ranges, while making clear that the small stratified sample is descriptive evidence.

Follow the guide's symmetric order: approved sanity checks on both sides, one full
15-task repeat on each side, then the remaining two repeats on each side. Investigate
request, trace, or grading discrepancies before scaling. No dataset publication,
Ready for Review transition, or model runs are part of this WIP handoff.
