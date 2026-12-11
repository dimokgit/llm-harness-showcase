# Nugget Processor

## Routing and authority

- `apply` (Coder Project generation-time action): follow `## Direct application` below.
- `propose | extract | add | prune | review | validate` (content actions): read `openai/execution_spec/wiki/nugget_content_management.md` and follow that action's workflow.

`openai/wiki/command-map.md` owns `\WIKI \NUGGET` command routing. `openai/concepts/llm_decision_nuggets__sot.md` owns nugget concepts and shape. The full live `openai/nuggets/*__nuggets.md` files own nugget truth and production applicability selection.

## Direct application

```text
apply:
    identify the active objective, evidence, and current material step
    files = every openai/nuggets/*__nuggets.md file
    read every file in full with one Local_Repo.read_many_files call
    candidates = every nugget across the loaded corpus
    selected = every materially applicable candidate, cardinality 0..N, with no fixed candidate limit
               select for material relevance, not by predicting whether it will change the result

    apply the selected live nugget rules before settling or performing the current material step

    while producing the response:
        when the current material step becomes materially new or changes:
            re-evaluate applicability against the same already-loaded live corpus
            apply any newly applicable nuggets before settling or performing that material step

    check the draft against every selected applicable live nugget before sending
```

Application rules:


- If any discovered live nugget file cannot be read completely, stop nugget application and report the unreadable required source.

## Application safeguards

- A nugget counts as causally applied only when selected before its governed material step and materially shaping or constraining it. Later consultation or a receipt alone does not establish causal application.
- When a selected nugget conflicts with current evidence or another governing artifact, surface and resolve possible staleness, misapplication, or drift. Stronger user, project, source-owner, deterministic, safety, validation and interface authority controls within their scope.
- Report each participating relevant nugget as `<repo-relative-nugget-file>:<1-based-line> — <concise task-relevant description> — <truthful observed effect>`. `confirmed` or `reinforced` are valid when accurate; receipt wording is not proof of causal application.
