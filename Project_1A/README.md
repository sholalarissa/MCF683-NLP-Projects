# Project 1A · Does this model work here?

University of Buea · MCF683 · Week 1

A Douala phone shop wants to sort customer feedback. The model missed 11 of 31 complaints. Staff should read every queue during a trial.

[Owner report](Owner_Report.pdf) · [Notebook](Project_1A_Sentiment_Analysis.ipynb) · [Scores](results.csv)

## Reproduce the scores

Use Python 3.11 in a fresh environment. In this folder run the commands below, open the notebook and select Run All.

~~~sh
python -m pip install -r requirements.txt
python -m jupyter lab
~~~

The public notebook works offline after installation. It calculates agreement from agreement.csv and per-language scores from counts.csv. Rows represent human labels and columns represent model predictions in counts.csv. The notebook checks the results against results.csv, where scores range from 0 to 1. The charts express scores as percentages. categories.csv contains one count per main error category. These tables come from the saved run, not a second model run.

## Rebuild a comparable private sample

Collection was manual. The preparation script assembles screened inputs. A new sample will differ because posts change and contributions are private. Never upload private inputs, outputs or screenshots. Keep the original study folder separate.

1. In an empty local folder copy collect.py, run_private.py and both requirements files. Use the original private files directly for an exact rerun or follow steps 2–5 for a new sample.
2. Sample short feedback on phones, accessories, delivery, service or repairs at Cameroon businesses. Look through Pages Jaunes du Cameroun (Kwiza Playce in Yaoundé and Lunga’s in Douala), Oraimo Cameroon, Glotelho app feedback, Google Play and local shop reviews. Keep one opinion per item, with enough surrounding text to interpret it. Mark excerpts in the source field. Exclude advertisements, duplicates, children’s content and personal identifiers. The original online sample included 40 English, 40 French and one mixed review.
3. Ask consenting adults to describe their own experiences in their usual Pidgin or mixed language. Explain the coursework purpose and private use. The original 39 contributions came from 20 adults. Keep spelling and emojis. Remove names, handles, numbers and addresses before saving. Use general source categories for direct contributions.
4. Create UTF-8 online.csv and consented.csv with columns language, review, source. Use English, French or Pidgin or mixed as the exact group values. Run `python collect.py` once. New IDs reflect input order. Never reuse earlier labels for a new collection.
5. Give both readers the same reviews. Independently fill label in labels_A.csv and labels_B.csv with positive, neutral or negative. Use the main opinion, or neutral for balanced or purely factual messages. Keep both originals. After comparing them, fill final_label in decisions.csv for disputed IDs only. Keep all 120 ID rows.
6. Install with `python -m pip install -r model-requirements.txt` and run `python run_private.py` alongside reviews.csv and the three label sheets. The first run downloads the pinned Cardiff NLP model. The script uses CPU and saves results to local_run. Start each new experiment in a fresh folder. Review each wrong prediction privately and enter one category and a short explanation in private_errors.csv. Use only aggregated counts publicly.

## Ten-minute demonstration

- Minutes 0–2. Explain the shop’s decision, consent and sampling.
- Minutes 2–4. Show independent agreement and why the readers resolved seven cases.
- Minutes 4–6. Explain the pinned model, run the scoring cells and compare the three groups.
- Minutes 6–9. Walk through the three paraphrased errors in Section 7.3. Explain the risk of missing complaints. Keep original messages private.
- Minutes 9–10. Present the trial recommendation and explain what to measure next.

AI assistance supported code preparation, error categorisation and drafting. The independent annotation sheets and agreed labels were supplied by the student.
