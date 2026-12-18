# Grounded or Not

A small, deterministic Python checker that compares generated answer claims with a reference policy. It uses only the Python standard library; no model, API key, network access, or paid service is involved.

## Run the examples

From the project root:

```powershell
python run_examples.py
```

The `examples/` directory contains one fully supported, one unsupported, and one partially supported case. The partial case has two clauses: the travel approval clause is supported, while its changed airfare limit is only partially supported.

## Check your own files

```powershell
python -m grounded_or_not.cli --policy path\to\policy.txt --answer path\to\answer.txt
```

Each output claim includes exactly one verdict (`SUPPORTED`, `NOT_SUPPORTED`, or `PARTIALLY_SUPPORTED`), a brief reason, and the best matching policy sentence when available.

## Run the Streamlit app locally

Install the app dependency from the project root:

```powershell
python -m pip install -r requirements.txt
```

Start the local web interface:

```powershell
streamlit run app.py
```

Paste a reference policy and an AI-generated answer into the two text areas, then select **Check Answer**. The app uses the same local checker as the CLI and displays each claim's verdict, explanation, and matching policy evidence. It does not call an external AI service.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

## How it works

The checker separates text at sentence punctuation, then splits clauses at `and`, `but`, and `while`. It compares each clause with policy sentences using overlap of informative words. It also extracts common numeric forms, percentages, dates, and amounts, and checks a small set of negation words. Those details must agree before a close textual match is called supported.

- **SUPPORTED:** high word overlap and matching extracted details.
- **PARTIALLY_SUPPORTED:** meaningful topic overlap, but incomplete wording or a missing/different amount, date, number, or negation.
- **NOT_SUPPORTED:** no meaningful overlap with policy evidence.

The best matching policy sentence is included as evidence. Explanations describe the heuristic result, not a proof of entailment.

## Limitations

This is a transparent text-matching baseline, not a semantic reasoning system. It can miss paraphrases and synonyms, mishandle unusual sentence or clause structures, and fail to understand context, exceptions, or details expressed across multiple sentences. Word overlap can look convincing even when meaning differs. The number/date extraction recognizes common formats only, and negation handling covers a short list. Treat its verdicts as review aids and inspect the quoted policy evidence, especially for important decisions.
