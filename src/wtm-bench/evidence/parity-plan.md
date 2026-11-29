# Proposed parity plan — awaiting team confirmation

No model parity has run. Oracle replay and native grading comparisons are working
offline checks. The live Harbor model bridge and exact-request transport checks
still need implementation. Please approve the proposed parity setup before any
API-backed run; the oracle decision below is a separate unresolved gate.

## Oracle decision requested

The existing oracle evidence was produced by adapter commit
`6470d9469359107f817b60b33754a3a15eb77372`: all 150 tasks ran, 147 earned 1.0,
two earned 0.8, and one earned 0.0, with no missing tasks or exceptions. See the
[per-task results](oracle-results.json) and [source reproductions](source-issues.json).
The subset selector and plan update do not change prompts, task templates, oracles,
or grading. This is not a new oracle run or a 150/150 passing result.

Keep all 150 public Level 5 tasks in the adapter. Two scatter-chart references
(`Backward_EnronFuse.2183`, `.2284`) score 0.8 against themselves under the pinned
native grader. Task `.1419` has seven input employees but an unrelated 1,505-record
reference pivot cache. These prevent the requested unmodified 150/150 oracle gate.
Task `.1322` has a prompt/reference grouping mismatch, and `.1682` omits a numeric
input parameter supplied by its reference. **Does the team prefer upstream fixes
for `.2183`, `.2284`, and `.1419`, or an explicitly documented change in scope?**
The two additional caveats remain visible for that decision. No grader patch,
target correction, or task exclusion has been applied.

## Proposed fixed sample

Fifteen tasks, three per artifact stratum, selected by ascending numeric upstream
ID within each stratum after setting aside the five source-issue IDs above for this
proposed sample only. The full adapter excludes none. Artifact types include both
single-type and combined chart/pivot workbooks; this is a coverage sample, not a
random estimate of the full split. The team can revise the sample before freezing it.

The existing [parity-subset.json](../src/wtm_bench/parity-subset.json) is the single
source of truth for the CLI. Its contents are unchanged; it now lives inside the
Python package so an installed wheel can find it outside the source checkout.

| Stratum | Upstream IDs (all prefixed `Backward_EnronFuse.`) |
|---|---|
| Cell edits | 131, 187, 192 |
| Charts | 1329, 1334, 1335 |
| Conditional formatting | 1230, 1933, 2035 |
| Pivot tables | 1321, 1328, 1330 |
| Charts and pivot tables | 2171, 2172, 2938 |

With the pinned source/data and the adapter installed, use a clean output path:

```bash
wtm-bench --split parity \
  --upstream-dir /path/to/pinned/WTM-Bench \
  --bench-parquet /path/to/pinned/enronfuse_bench.parquet \
  --output-dir /tmp/wtm-parity
```

Omitting `--split` (or using `--split bench`) still generates all 150 tasks.
`--task-ids` and `--limit` retain their existing behavior on the default bench
selection, including filtering IDs before applying the limit. `--split parity`
rejects either selector, so it always selects the recorded 15 tasks. This command
generates task directories only; it does not run an oracle or call a model.

## Runs and preliminary checks

Use three independent, uncached repeats per side: 15 × 3 × 2 = **90 formal task runs**.
Do not substitute the published WTM scores or these oracle results for either side.
Propose a separate paired smoke check on five tasks (the smallest numeric ID in
each recorded category), once per side: **10 additional task runs**, subject to
separate budget approval. These checks are not part of the 90 formal runs or their
reported repeat means. No smoke checks or formal parity runs have been performed.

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

Proposed settings on both sides: 10 assistant turns, temperature 1.0,
`tool_choice="auto"`, `no_think=false`, and a 4,096-token maximum per completion.
As in the native loop, omit `top_p`, seed, and penalty arguments on both sides;
freeze the endpoint's reasoning settings and defaults with the exact model ID.
Use 60 seconds per Python tool call, a proposed 120-second model-request timeout,
and a 900-second task deadline on both sides. The 60-second executor timeout and
Harbor's 900-second agent cap work today. The explicit request timeout and native
task deadline must be implemented symmetrically with the live bridge. The token
limit and timeout overrides are proposals, not published baseline settings.
Ask the team to designate one low-cost, tool-capable **exact model ID**, endpoint,
reasoning settings, and API quota. Freeze these values before the first model call.
Use the same retry policy, output limit, concurrency, and network policy on both
sides; log failed/retried requests and include their usage in the cost accounting.

At that output cap, the 90 formal runs allow at most 3,686,400 requested completion
tokens before input tokens and any retries. The proposed 10 smoke task runs add
up to 409,600 requested completion tokens on the same limits. These are token
ceilings, not dollar estimates. The team must approve a monetary/token cap and
supply the endpoint quota, with the smoke allowance identified separately. Use no
personal API funds.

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

### Reporting and matching rule

Apply the following separately to `cell_grade` and the trace-dependent rollout
`score`. For each side and each repeat, compute one mean across all 15 task scores.
Publish those three repeat means as `original_runs` and `harbor_runs`, then report
each side's mean of the three repeat means ± sample SEM (`sample_sd / sqrt(3)`).

The acceptance test compares the observed ranges of those repeat means:

```text
max(original_runs) >= min(harbor_runs) AND
max(harbor_runs) >= min(original_runs)
```

Use the unrounded repeat means for this test. Both metrics must match separately.
SEM is for reporting; overlap of mean ± SEM intervals is not the acceptance test.
Publish task-level results, completion/error rates, and paired differences. If MSE
is included, label it as a diagnostic, not an acceptance threshold. The small
stratified sample is descriptive evidence about this subset.

Follow the guide's symmetric order: approved sanity checks on both sides, one full
15-task repeat on each side, then the remaining two repeats on each side. Investigate
request, trace, or grading discrepancies before scaling. No dataset publication,
Ready for Review transition, or model runs are part of this WIP handoff.

## Parity approval requested

Please confirm the 15-task scope, three repeats per side, both metrics and the
matching rule, and the separate smoke-check allowance. Please designate or approve
one exact tool-capable model ID, endpoint, reasoning settings, and team-provided
budget. Resolve the oracle decision above separately before proceeding to runs.
