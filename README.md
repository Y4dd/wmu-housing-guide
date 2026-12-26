# The Unofficial Guide to WMU housing

Ask a question about living on or off campus at Western Michigan University and get an answer drawn only from a small set of documents, with its sources. I built it after a bad experience finding housing here.

**The documents are a snapshot from June 2026.** Check rates, fees and legal points with the original source before you rely on them.

## Run it

```bash
pip install -r requirements.txt
cp .env.example .env    # add a free Groq key
python ingest.py        # builds the local search index
python app.py           # then open the localhost address it prints
pytest                  # tests
```

## How it works

1. **Documents:** eight Markdown files in `documents/` cover residence halls, campus apartments, landlords, off-campus complexes, neighborhoods, winter commuting, Michigan deposit law and utility costs.
2. **Chunks:** each `##` section becomes one chunk, 66 in total.
3. **Search:** `multi-qa-MiniLM-L6-cos-v1` embeddings in ChromaDB return the five closest chunks. The model is tuned on question and answer pairs, which is what this is.
4. **Answer:** Llama 3.3 70B on Groq is told to answer only from those chunks, or say it doesn't have enough information. The app lists the retrieved files separately, so you can check the model's own citations.

## What I got wrong first

I began by splitting on both `##` and `###`, which made 126 small chunks. A section like "What Students Say" was then found without the name of the complex it described, so the model answered without knowing which building it was about. Splitting on `##` alone keeps each complex together and fixed two of my five test questions.

## Evaluation

Five questions, checked by hand:

| Question | Result |
| --- | --- |
| Which is cheaper, on or off campus? | Accurate |
| What is the closest off-campus option? | Accurate |
| How is off-campus transportation? | Partly: explains the routes but doesn't say the bus is free with a Bronco Card |
| Does Hunter's Ridge include utilities? | Accurate |
| What is the most dangerous area to rent in? | Accurate |

The miss is a vocabulary gap: the question never mentions cost, so the chunk with the fare ranked 8th and only five are used. Generating several versions of the question before searching is the fix I would try next. Five questions is a small test, not proof of accuracy.

## How it was built

Coursework for CodePath's Applied AI Engineering program (AI201, 2026), starting from the [course starter repo](https://github.com/jamjamgobambam/ai201-project1-unofficial-guide-starter). I chose the sources and the design, made the decisions above, and reviewed and tested the result. Claude Code wrote most of the code. It also summarized the sources into the files in `documents/` and re-checked them, and I had to send it back for details it missed.
