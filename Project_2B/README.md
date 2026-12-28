# Project 2B – A Tokeniser for a Language That Has None

University of Buea · MCF683 NLP for Neural Networks · Week 2  
Shola Larissa Nyuy-Yeni · 2026/2027

## Aim

I wanted to see how often a tokeniser splits Cameroonian Pidgin words into smaller pieces. I trained three Byte Pair Encoding (BPE) tokenisers and compared them with [Multilingual BERT](https://huggingface.co/google-bert/bert-base-multilingual-cased).

## Data

I used the Pidgin column (`wes`) of [Turaco Research’s English–Cameroonian Pidgin dataset](https://huggingface.co/datasets/turaco-research/Turaco-NLLB-mt-en-wes-cleaned-dataset), listed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I used public translations and collected no new messages. I could not verify the original number of contributors or how they gave consent.

I normalised the text using Unicode NFC, converted it to lowercase and removed extra spaces, empty entries and duplicates. I kept punctuation, hyphens and spelling differences. The training file contains 25,087 entries and 487,900 words. After cleaning the test set and excluding matches with the training set, I had 1,353 test entries.

## How to run the project

1. Open `Project_2B_Cameroonian_Pidgin_Tokeniser.ipynb` in Google Colab.
2. Connect to a runtime with internet access so the notebook can download the dataset and the multilingual tokeniser.
3. Choose **Runtime → Run all**. The notebook installs the libraries, prepares the text, trains the three tokenisers and compares the results.

## Test results

Fertility is the total number of tokens divided by the number of words separated by spaces.

| Tokeniser | Test words | Tokens | Fertility |
|---|---:|---:|---:|
| BPE 1000 | 26,612 | 33,428 | 1.2561 |
| BPE 4000 | 26,612 | 28,077 | 1.0551 |
| BPE 8000 | 26,612 | 27,284 | 1.0253 |
| Multilingual BERT | 26,612 | 36,411 | 1.3682 |

![Average tokens per word by tokeniser](fertility_comparison.png)

BPE 8000 used 25.07% fewer tokens than Multilingual BERT. It kept `pikin` whole while BERT produced `pi` and `##kin`. In `giv-am`, the verb and object pronoun are joined by a hyphen. BPE 8000 kept the whole form. BERT produced four tokens, including the hyphen. The way each tokeniser handles punctuation affects the comparison.

## Three difficult examples

- **Wetin** means “what”. All three BPE tokenisers split it into `we / t / in`. This spelling was absent from the training word counts.
- **Palava** means “trouble”. It appeared 12 times in training. BPE 1000 produced `p / al / a / va`, while the two larger models kept it whole.
- **Small-small** means “little by little”. BPE 1000 split the repeated word at the hyphen. BPE 4000 and BPE 8000 kept it together.

These examples were tested separately. Only `small-small` appeared in the cleaned test word counts. Many texts are religious, so I would also test everyday messages before choosing a tokeniser for a spell-checker. This experiment measured word splitting, not spelling accuracy.

## Files

- `Project_2B_Report.docx` – one-page report
- `cameroonian_pidgin_corpus.txt` – cleaned training text
- `pidgin_bpe_1000.json`, `pidgin_bpe_4000.json`, `pidgin_bpe_8000.json` – trained tokenisers
- `fertility_results.csv` and `fertility_comparison.png` – results and chart
- `linguistic_analysis.csv` and `word_frequency.csv` – word examples and counts
