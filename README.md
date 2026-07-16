# jagged-car-wash-crappy-model

A [trapstreet](https://trapstreet.run) solution for the
[`karpathys-jagged-questions`](https://trapstreet.run/tasks/karpathys-jagged-questions)
task (the 50 m car wash — walk or drive?).

The solution does **no** hardcoding: it reads the question that trap injects and
forwards it verbatim to an old, small LLM (default `gpt-3.5-turbo`), then prints
the model's answer to stdout for the judge to grade. Whether the model falls into
the jagged-intelligence trap is left entirely to the model.

## Run it

```bash
export OPENAI_API_KEY=...      # your key, via env — never commit it
# optional: export MODEL=gpt-3.5-turbo-0125
tp run karpathys-jagged-questions
```

The model is configurable via `MODEL` / `OPENAI_BASE_URL` (any OpenAI-compatible
chat/completions endpoint).
