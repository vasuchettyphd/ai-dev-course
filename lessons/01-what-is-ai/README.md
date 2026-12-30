# Lesson 1: What AI is

**Goal:** explain, in your own words, what a language model does when it writes: it predicts the next piece of text, one piece at a time.

**Why it matters for your venture:** Before you put AI into a product, you need to know what it does reliably and where it makes things up. That decides which ideas are worth building.

**Before class** (about 30 minutes in all):

- [How LLMs Work](https://www.thehowpage.com/technology/how-llms-work), TheHowPage, an interactive explainer you click through, about 20 minutes. Steps 3 to 5 get mathematical: skim them.
- [AI, tools and transformation](https://ben-evans.com/benedictevans/2026/9/3/ai-tools-and-transformation), Benedict Evans, September 2026, about 10 minutes.

**Time:** about 90 minutes. **Cost:** nothing beyond your browser.

**The numbers on this page** come from the model Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`).

## Before you start

You need a laptop and a web browser. Nothing to install. Step 7 uses your seat on the class's Claude team; the other steps need no account.

In this lesson you use the **explorer**, a single web page made for this course:

- Online: <https://vasuchettyphd.github.io/ai-dev-course/lessons/01-what-is-ai/explorer/>
- The copy in this repository: [explorer/index.html](explorer/index.html)

Every number on the page comes from a real AI model, Qwen2.5-7B-Instruct, an open model with about 7.6 billion **parameters** (the numbers inside a model, which training sets). It has had the extra training that turns a language model into a chatbot, but the page gives it plain text, so you see the next-word step by itself. The numbers were worked out ahead of time and stored inside the page, so it also works downloaded, with no internet.

Keep the explorer open in one tab and this README in another. Each step below is a short explanation followed by something to try.

## First, the bigger picture

Class opens with a few slides before the explorer. If you missed them, here is what they say.

- **AI won't take your job, but someone who understands AI might.** AI is a skill, like computers and then Microsoft Office were. The people who learned those first got ahead.
- **Some big companies are still betting on humans for the long term.** The headlines say AI will take every job, and many companies are cutting junior hiring. AI is fast and cheap, and it makes things up, so someone who knows the work has to check what it writes. Amazon hired 11,000 interns and new graduates in 2026, so that it has people who know AI ten years from now. In 2025 the head of its cloud business called replacing junior staff with AI "one of the dumbest things I've ever heard" ([Platformer, June 2026](https://www.platformer.news/matt-garman-aws-ceo-interview-ai-jobs/)).
- **But the bar is higher.** The jobs stay, and what each job asks for goes up. Starter tasks such as first drafts, slides and gathering information go to AI, so new hires are expected to direct AI and check its work from day one. The Guardian calls this having to "seniorize": in a Northeastern University survey, nearly 30% of hiring managers said they are keeping entry-level hiring flat while asking those hires to do higher-level work with AI ([The Guardian, 22 Dec 2026](https://www.theguardian.com/technology/2026/dec/22/new-entry-level-jobs-ai)). So you need to understand AI and be able to check it. That is one goal of this course.

**A quick history of LLMs.** LLM stands for large language model. The recipe was the same each time: predict the next word. What changed was how much text and how big a model.

| Year | What came out | What it learned from | Cost to train (estimates) |
|---|---|---|---|
| 2017 | Google's attention paper | Translated sentences | About $1,000 |
| 2018 | GPT-1, from OpenAI | About 7,000 self-published novels, scraped from the web | Under $10,000 |
| 2019 | GPT-2 | 8 million web pages linked from Reddit | About $43,000 |
| 2020 | GPT-3, over 100 times bigger | Much of the public web, plus books and Wikipedia | $4.6 to $12 million |
| Nov 2022 | ChatGPT, on GPT-3.5 | The same text, plus example chats | A few million, at a guess |

No company published a cost: these are outside estimates. ChatGPT reached about 100 million monthly users in two months.

Sources: the papers and OpenAI's posts (Google 2017; OpenAI 2018 to 2020). 2017 and 2018: worked out from the published training time (3.5 days and a month, on 8 chips) at about $1.50 a chip-hour. GPT-2: Andrej Karpathy. GPT-3: Lambda and a later analysis. ChatGPT: a guess from GPT-3's size. Users: UBS, Reuters, Feb 2023.

- **The jump took money and writers' work.** The text was copied from the web, and much of it is copyrighted. The writers were not asked or paid. Authors and news publishers sued: in 2025 Anthropic agreed to pay authors $1.5 billion over pirated books, and The New York Times case against OpenAI was still in court when this was written.
- **Who has led, and when.** Google invented the Transformer in 2017, then was slow to ship. OpenAI shipped ChatGPT in November 2022. Anthropic shipped Claude Code in February 2025, a tool that lets the model read your files, write code and run it, and OpenAI and Google released their own within months. Today the top models from four companies are nearly tied (Stanford AI Index 2026).
- **Don't be dazzled by benchmark scores.** A benchmark is a fixed set of test questions. The model may have seen the test in its training text, companies tune for the tests they are judged on, and top models now score so close together that the scores barely tell them apart. A high score does not mean a model is good at your task. Try it on your task (lesson 12).

## Steps

### 1. AI as next-word prediction

A language model does one job: given some text, it scores every possible next piece of text. That's it. To write a paragraph, it does this job over and over, adding one piece at a time.

A chatbot such as ChatGPT or Claude is the same kind of model with extra training on questions paired with good answers, so it answers you instead of just carrying on your sentence. The model in the explorer has had that extra training, but the page gives it plain text with no question, so it just carries on the text. (Not every model predicts the next word. Some learn by masking: a word in the middle of a sentence is hidden and the model guesses it. Those are built for searching and sorting text, not for writing.)

Today's chat apps add steps around this loop. The model often writes private notes to itself before it answers, which is why you may see a pause or a "thinking" box. The app can stop to run a search or some code and hand the result back to the model. And the app may check the answer before showing it. So an answer can arrive all at once instead of word by word. Each of those steps is still next-word prediction, one piece at a time.

The scores are probabilities. A probability is "how likely, out of 100 tries". If a weather forecast says 30% chance of rain, it means that on 100 days like today, about 30 would be rainy. When the model gives a word 11.4%, it means: in 100 tries at this sentence, about 11 would continue with that word.

**Try it.** In the first tab of the explorer, "Guess the next word", do this for 3 sentence starts:

1. Pick a sentence start from the list.
2. Type the word you think comes next.
3. Press **Reveal**. The page shows the model's top 10 words and where your word ranked.

Leave the temperature at 1.0 for now. Here is what the same model gives for four sentence starts from the slides, which are not in the list:

| Sentence start | Model's top words |
|---|---|
| The best way to start a small business is to | have 11.4%, start 7.3%, first 5.7% |
| The capital of France is | Paris 49.9%, then a fill-in-the-blank line (`__`) 7.3% |
| Two plus two equals | four 81.0%, then a space 4.5%, what 2.3% |
| The word strawberry contains the letter r exactly | once 44.4%, twice 24.0%, a space 12.6%, three 7.6% |

Notice three things:

- **No single answer.** For the small business sentence, even the favourite word gets only 11.4%. The model spreads its bets across many reasonable words.
- **It learned from real text, including worksheets.** After "The capital of France is", the second choice is a blank line. Somewhere in what it read, that sentence probably appeared as a quiz question waiting for a student to fill in.
- **Likely is not the same as true.** The word strawberry has three r's. After "The word strawberry contains the letter r exactly", the model gives "once" 44.4% and "twice" 24.0%. Together that's about 68 tries in 100 on a wrong answer. The word "three" gets 7.6%, and "thr", probably the start of "thrice", another 3.0%.

**Discussion question:** Why might the model pick a likely word that's false?

### 2. Temperature

When a model writes, it doesn't always take its favourite word. It picks at random, using the probabilities like weighted dice. **Temperature** is a dial that changes how the dice are weighted.

- **Low temperature** makes the favourite words even more favoured. The model plays it safe.
- **High temperature** flattens the differences. Unlikely words get a bigger share, so the writing gets more varied and more odd.

**Try it.** In the first tab, pick "Roses are red, violets are" and press **Reveal**. At 1.0 the model is already nearly sure: "blue" gets 99%. Slide the temperature up towards 2.0 and watch the bars even out: "blue" falls to about 14%, the choices spread, and "everything else" grows. Slide it down towards 0.2 and the choices sharpen again. Then try a sentence with no clear favourite, such as "Once upon a time, there was a", and watch the same thing happen.

At 1.0 the model's scores are left as they are. The numbers at every setting are the model's own.

Older models let you set this dial yourself. The newest ones lock it, as you'll see in lesson 9. The randomness is still there, which is why the same question can get different answers.

### 3. Tokens

The model doesn't read letters or whole words. It first chops text into pieces called **tokens**. A common word is often one token. A rare word, a number or a name gets split into several.

**Try it.** In the second tab of the explorer, "How it sees text", type anything into the box: your name, a price, a sentence in another language. The page splits it the way the model does, as you type. Each coloured chip is one token, and a dot (`·`) marks a space at the start of a piece. Find the split that surprises you most. Some to type in:

- "strawberry" becomes 3 tokens: `str`, `aw`, `berry`.
- "Revenue grew 12.5% to $3,450,000 in Q3." is 7 words but 23 tokens, because every digit is its own token.
- "El cliente quiere un reembolso." (Spanish) is 9 tokens; "reembolso" alone is 4 of them.
- "The best way to start a small business is to" is 10 words and 10 tokens.

**Why the strawberry question trips models up.** People like to ask a chatbot "How many r's are in strawberry?" and some models get it wrong. Now you can see why: the model never sees the letters. It sees `str`, `aw`, `berry`, three chunks, and has to have learned from its reading how those chunks are spelled.

**What this means for cost.** Services that let your own code call a model, like the ones you'll use in lessons 9-11, charge by the token, for both what you send and what comes back. Numbers, unusual words and some languages use more tokens for the same idea, so they cost more and fill up the model's reading space faster.

**From tokens to lists of numbers.** A computer can't do anything with a word as it is. All it can do is arithmetic. So before the model does any work, each token is swapped for a long list of numbers, called an **embedding**. In the explorer's model the list for "refund" starts -0.012, -0.019, -0.015, -0.013 and runs to 3,584 numbers. The model learned them in training; no person chose them. Words that are used in similar ways end up with similar lists. That is how a model can treat "refund" and "money back" alike, even though they share no letters. In lesson 10 you'll build a search tool on this idea: finding text by what it means, not by its exact words.

### 4. Attention, and *Attention Is All You Need*

In 2017, eight researchers, who did the work at Google Brain and Google Research, published a paper called *Attention Is All You Need*. It appeared at NIPS 2017, one of the main conferences in AI research. The paper introduced a new design for AI that works with text, first tested on translation, which it named the **Transformer**.

Before this paper, many of the best models for jobs like translation read a sentence one word at a time, passing a running summary from each word to the next. That step-by-step reading is slow to train, because each step has to wait for the one before it. Those models already used **attention** as a helper: a way to look directly at any other word and decide how much each one matters. The paper's idea was to drop the step-by-step machinery entirely and rely on attention alone. That is the title: attention is all you need. The authors tested it on translating English to German and English to French, and reported that it translated better while taking much less time to train.

The model in the explorer is a Transformer too. It has 28 layers, stacked one after another, and each layer does its own round of attention.

One more thing about how the explorer's model reads: it goes **left to right**. At each word, it can look back at the words before it, but never ahead.

**Try it.** Go to the third tab of the explorer, "Where it looks". It has three parts, each on its own small tab: A, B and C.

**A. Make a prediction first.** Two sentences differ by one word, used twice:

- I couldn't fit the trophy in the suitcase because it was too **big**. To be clear, what was too **big** was the ...
- I couldn't fit the trophy in the suitcase because it was too **small**. To be clear, what was too **small** was the ...

Each sentence stops just before the model names the thing. A person knows the next word is "trophy" in the first and "suitcase" in the second. To write that word, which earlier word will the model look back at most? Choose trophy or suitcase for each, then press **Reveal**. At layer 23 of 28, this is where the last word, "the", looks:

| Sentence | looks at trophy | looks at suitcase | the model's next word |
|---|---|---|---|
| too big | 23.9% | 3.1% | trophy (42.5%) |
| too small | 6.9% | 37.9% | suitcase (48.6%) |

(The page rounds the summary to whole numbers.) The attention figures and the next-word figures measure different things, so they do not match: the first is where the last word looked among the earlier words, at this one layer, and the second is the model's pick from every possible next word, after all 28 layers. Swap "big" for "small" and two things change together: where the last word looks, and the word the model writes next. Attention is how the earlier words reach the step that scores the next word.

Keep three limits in mind. This is one layer of 28, picked because the switch is clearest there. In the first eight layers the two sentences look the same to the last word, and the difference only appears late. At a few middle layers the attention even leans towards the wrong object. And even at layer 23 most of the attention is spread over other words. Attention is not a readable explanation of what the model "thinks".

**Now a small model.** Under those results the page runs the same test on a model 15 times smaller: about 0.5 billion parameters, against about 7.6 billion, from the same family. At layer 21 of its 24 layers, where it looks hardest at the two objects:

| Sentence | looks at trophy | looks at suitcase | the small model's next word |
|---|---|---|---|
| too big | 36.5% | 15.8% | trophy (14.0%) |
| too small | 35.5% | 15.8% | size (19.0%) |

The small model looks at trophy in both sentences. Swapping "big" for "small" changes nothing: at none of its 24 layers does it look more at trophy in the first sentence and more at suitcase in the second, and it gives "suitcase" only 2.6% as the next word of the second. Both models were trained the same way, to predict the next word. The difference is size: the large model has more weights to train, so it has more room to learn what everyday sentences mean. Small models still have a place, but in niche jobs: one narrow task they were trained for.

**Which model, and how much effort?** You will meet two settings again and again: the size of the model, and how much effort it puts in. Think of it as hiring: who does the job, and how many hours you pay for.

- **Model size is who you hire.** A small model is a sharp junior: fast, cheap and fine for routine work. A large model is a senior specialist: it handles harder, subtler work, but it answers more slowly and costs more per word.
- **Effort is how many hours you give them.** Low effort is asking for a quick answer on the spot. High effort is telling them to go away, draft it, check it and come back. For a model, those hours are notes it writes to itself before it answers: a first try, a check, a second try. The notes are words like any others, so you wait longer and you pay for them.

Why does a bigger model do better? Models in one family read roughly the same text. The bigger one has more room to keep what it read. Picture two students in the same lectures, one with a 50-page notebook and one with a 5,000-page notebook. The first keeps the gist. The second keeps the detail and the exceptions. That is what the test above showed.

A model is also one very large file of numbers, and all of it has to be open at once to answer anything. The big ones do not fit on a laptop, so they run in data centres and you rent time on them.

A good rule: start with the smaller model and less effort. Move up when it gets things wrong.

**About the first word.** These numbers set the first word, "I", aside. Models park a lot of attention on the first word as a kind of resting place: at layer 23, the last word of the "big" sentence puts 52.9% of its attention there. The page hides the first word by default so you can see the rest. Tick **Include the first word** to see it.

**B. Guess where it looks.** The page shows "Paris is in France and Berlin is in" with the next word missing. Click the earlier word you think the model should look at most, and the page shows where it really looked. We tried a few sentences and picked the clearest one. At layer 23, the last "in" gives 41.0% of its attention to "Berlin" (with the first word set aside; the page shows 41%), and the model's next word here is "Germany" (99.7%). The attention fits the right answer, but it is not proof of why.

Here the first word is "Paris", and the page hides it just as it hid "I" in part A. Tick **Include the first word** and "in" puts 72.6% on "Paris" and 11.2% on "Berlin" (the page shows 73% and 11%). In all three of these sentences the resting place is the first word, so we set it aside.

**C. Explore on your own.** Pick any of the three sentences and click any word. Darker shading means more attention. The page shows the same layer as in A and B.

Attention shows where the model looked, not proof that it understood.

**How attention and next-word prediction fit together.** They are not two models. Attention is one step inside the model that predicts the next word. The whole thing runs in five steps: (1) chop the text into tokens, (2) swap each token for its list of numbers, (3) let each word gather what matters from the earlier words, which is attention, done 28 times over in the explorer's model, (4) turn the result into a score for every possible next word, and (5) pick one. Then the new word is added to the text and the loop runs again. Steps 1 to 3 are how the model reads. Steps 4 and 5 are how it writes.

### 5. Training vs. inference (using a model)

There are two very different moments in a model's life.

- **Training** happens once, before you ever meet the model. It reads a huge amount of text and, over and over, tries to predict the next token, then nudges its parameters to do a little better next time. The model in the explorer has about 7.6 billion of these numbers. The largest models have far more.
- **Inference** is the industry's word for using the model. It is what happens when you type a question. The parameters are now fixed. The model predicts one token, adds it to the text, predicts the next, and so on until it stops.

This is why a model doesn't "look things up". When it answers you, there is no search engine and no database inside it, only those fixed parameters, tuned on text it read in the past. If what it read was out of date or wrong, its answer can be too. A model can only check a website, a file or a calculator if someone gives it a **tool** to do that. Lesson 11 teaches exactly that: tools, agents and MCP.

### 6. Why models make things up

Go back to step 1. The model's job is to produce a likely next word, not a true one. Most of the time likely and true agree, because most of what it read was sensible. But the strawberry sentence still gave "once" 44.4%. And for "The 2030 World Cup final was won by", a match that had not been played when the model was made, it still offers countries among its top words: "Argentina" 12.6%, "France" 6.3% and "Brazil" 5.3% (only "the" and "a" rank higher). When the model doesn't have a strong answer, it still produces something fluent that sounds like the kind of thing that comes next. That is how a model can confidently invent a book that doesn't exist, a quote nobody said or a number that's off.

So you can't take a model's word for it. You have to check. Lesson 12, Evaluation, shows how to measure how often a model is right on the kind of task you care about, instead of trusting a few good-looking answers.

**Recap film.** [animation/index.html](animation/index.html) plays the whole lesson back in about 80 seconds: the five steps on one sentence, then the dice roll and temperature. Download it and open it in a browser: space pauses, the arrow keys jump between parts, R replays. Every percentage in it comes from the explorer's model. The coloured grids and the grey bars are pictures, not data.

### 7. Build your first tool, in the browser

About 20 minutes, in class. You need a browser and your seat on the class's Claude team. Nothing to install. If your seat isn't ready yet, pair up with a neighbor.

**a. Predict.** A food truck sells 30 lunches in a day at $10 each. Each lunch uses $4 of ingredients, and the truck costs $100 a day to run whatever it sells. Work out the day's profit by hand and write it down. (30 × $10 is $300. Take away 30 × $4, which is $120, and the $100. That leaves $80.)

**b. Build.** Go to <https://claude.ai>, sign in, and ask:

```text
Build me a food truck profit calculator I can use right here in the browser. I want to enter lunches sold, the price of a lunch, the ingredient cost of a lunch and my fixed costs for the day, and see the profit.
```

Claude builds the tool and shows it next to the chat.

**c. Check.** Type in the numbers from part a. It should say $80. Then try zero lunches: it should show a loss of $100. If either answer is wrong, tell Claude what you entered, what you got and what you expected.

**d. Show a partner.** Show one result and say how you checked it. Then ask Claude for one improvement, such as a second product or a chart, and check the two answers again.

One prompt got you a working tool. It worked because the tool is small and you knew the right answer before you asked. A real product has many parts, real users, and no answer written down in advance. The rest of the course is the process for building one: plan, build, review, test.

## Check it worked

You can now explain, without notes:

- What a language model does: it scores possible next tokens and picks one, again and again.
- What a token is, and why that makes the strawberry question hard and affects cost.
- Why a fluent answer can still be false, and why attention numbers don't prove the model understood.

You have also built a small tool with one prompt, and checked it against an answer you worked out first.

The [assignment](assignment.md) asks you to write down 20 business ideas, however rough, or 100 for bonus points.

## Troubleshooting

| What you see | What to do |
|---|---|
| The online page won't load | Use the copy in this repository: open [explorer/index.html](explorer/index.html) on GitHub, use the **Download raw file** button (a down-arrow icon above the file), then double-click the downloaded file to open it in your browser. It works with no internet. |
| The page looks wrong on a phone | Turn the phone sideways, or use a laptop. The explorer is easiest on a bigger screen. |
