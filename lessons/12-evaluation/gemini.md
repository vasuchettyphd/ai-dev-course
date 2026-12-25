# Lesson 12 on the Gemini path

This page is for students on the **Gemini path**: no API credit, set up in lesson 9 (Google's free tier with `gemini-3.5-flash-lite`; see [lesson 9 on the Gemini path](../09-calling-a-model/gemini.md)). Your own AI feature already runs on Gemini, so almost all of lesson 12 is the same. Follow the [lesson 12 README](README.md) as written, with the changes below. Everything not mentioned here (the honesty rules, the Claude Code answers table, the branch, the merge commit) stays exactly as it is.

**Tested with** (28 October 2026): `google-genai` 2.30.0 and `gemini-3.5-flash-lite` on the free tier, for single calls (lesson 9). A full 20-case run on the free tier was tested on 29 October 2026, with a stand-in script on the deal screener's 20 listings (not a student's own evaluation script): 20 calls one after another took about 9 minutes, no 429, and 2 cases failed with 503 UNAVAILABLE ("This model is currently experiencing high demand"), which the retry-once rule covers.

## Cost and limits

Everything in this lesson is free. You make about 50 calls for your own runs (an estimate: three dev runs and one held-out run, with one call per case), and Google's free tier charges nothing for them. If you evaluate a RAG feature (an embedding call plus an answer call) or an agent, each case makes two or more calls, so count all of them against the per-minute and per-day limits. You don't run the deal screener in step 3 (see below), so there are no other calls.

The catch is the free tier's limits. Google limits how many requests you can make per minute and per day; Google says "View your active rate limits in AI Studio" (<https://ai.google.dev/gemini-api/docs/rate-limits>, read 28 October 2026). A 20-case run sends calls quickly, one after another, so you may hit the per-minute limit partway through. Error **429** means "too many requests": wait and try again. The daily count resets at midnight Pacific time.

Remember the free tier's other cost from lesson 10: Google uses what you send to improve its products, and human reviewers may read it. Google says "Do not submit sensitive, confidential, or personal information to the Unpaid Services" (lesson 10 step 2c quotes the terms). Your 20 test cases go to Google, so they must be course-safe (step 4d already says so; on this path it matters even more).

## Step by step

**Steps 1 and 2:** the same. Read them as written.

**Step 3, the deal screener's evaluation:** don't run it. The deal screener uses Claude for its listing step, so `python3 -m dealscreener.evaluate` needs a Claude key, which you don't have. Instead, read the course's recorded results in step 3b and the case 14 miss in step 3c. The lesson stands without running it: the same listing got two different answers in two runs, so one good run proves little. Your own runs in step 6 will show you the same thing on Gemini.

**Step 4, your test set:** the same.

**Step 5, the evaluation script:** use the same planning prompt, with two changes:

1. Replace `and print one line per case, the score, the misses and the cost.` with:

   ```text
   and print one line per case, the score, the misses, the input and output tokens for the run, and the cost: $0 on the free tier, plus what the run would cost on the paid tier ($0.30 per million input tokens, $2.50 per million output tokens, counting thinking tokens as output).
   ```

2. Add this sentence just before `I'm not a programmer`:

   ```text
   If a call fails with a 429 or 503 error, wait and retry it once; if it still fails, record that case as an error with a plain sentence and carry on.
   ```

Everything else in the prompt stays: never change the test cases, dev cases by default, `--held-out` only once, stop if there's no API key, save results without a key, read the key only from the environment, never read `.env`, offline tests with a fake model.

**Step 6, run it:** the same. Load your key the way your feature's README says (for most of you, `set -a; . ./.env; set +a` in the folder with `.env`, as in lesson 9). Your cost lines show the token counts, real cost $0 (free tier), and what the run would cost on the paid tier.

**A note on timing.** Like any model, Gemini can answer the same case differently from one run to the next, and any model can answer differently from run to run (README step 3c shows it). So run your two dev runs, your change and your re-run close together, on the same day if you can. If your scores change between days, say so in your report rather than guessing why.

**Step 7, review and finish:** the same, except the key searches. In **Files changed**, use the browser's Find for `GEMINI_API_KEY=` instead of `ANTHROPIC_API_KEY=` (it should show only the fake value in `.env.example`), and for both `sk-ant-` and `AIza` (Google keys usually start with `AIza`; an old Anthropic key could have been pasted in), including in the results files: only fake values are allowed. Merge with "Create a merge commit", as the README says.

## Hand-in differences

The [assignment](assignment.md) is the same, with the same points. One difference: in part (c)1, copy each run's cost line as your script prints it: the input and output tokens, real cost $0 (free tier), and what it would cost on the paid tier. Your report should still say what your score does and doesn't tell you, as everyone's does.

## Troubleshooting

| What you see | What to do |
|---|---|
| ERROR on some cases partway through, with 429 | You hit the free tier's per-minute limit. Your script waits and retries once; if cases still fail, wait a minute and run again. Don't add billing. The score counts only the cases that ran: say so in your report. |
| ERROR with 503 UNAVAILABLE, "This model is currently experiencing high demand" | Google's model is busy for a while. Wait a minute and run again; your script records the case as an error and carries on. |
| Most cases fail with 429, even after waiting a few minutes | You've probably reached the daily limit. Run the rest tomorrow: the daily count resets at midnight Pacific time. Check your limits in AI Studio. Don't add billing. |
| `ValueError: No API key was provided. Please pass a valid API key. ...` | The key isn't loaded: in the folder with `.env`, run `set -a; . ./.env; set +a`, and check `grep -c '^GEMINI_API_KEY=' .env` prints `1`. |
| `API key not valid` | Check the `GEMINI_API_KEY=` line in `.env`, or make a new key (lesson 10 step 2b). |
| Anything else | See the [lesson 12 README's Troubleshooting](README.md#troubleshooting) and [lesson 9 on the Gemini path](../09-calling-a-model/gemini.md). |
