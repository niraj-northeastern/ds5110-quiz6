# Week 9: Sampling, estimation, inference

DS5110 in-class notebook for both Week 9 sessions, on the Pima Indians Diabetes data:
selection bias, survivorship bias, sampling distributions, the bootstrap, permutation
tests and multiple comparisons.

## How to run

```
git clone https://github.com/niraj-northeastern/ds5110-quiz6.git && cd ds5110-quiz6
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
make all
```

`make all` downloads the raw file (once) and runs the notebook top to bottom from the
command line. The result, with every table and plot, is written to
`output/week09_sampling_inference.html`. `make data` only downloads the file. `make clean`
removes `output/`.

Needs Python 3.12 or newer and `make`. Every random step in the notebook is seeded, so a
rerun gives the same numbers.

| Step | File | Output |
| --- | --- | --- |
| Download | `src/download.py` | `data/raw/pima.csv` (never overwritten) |
| §1 to §6 | `week09_sampling_inference.ipynb` | `output/week09_sampling_inference.html` |

## Provenance

| Item | Value |
| --- | --- |
| Source URL | https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv |
| Downloaded on | 2026-12-02 |
| SHA-256 of the source file | `6bfe5d0f379d17a0e0819b996407e3c09bf80febd4287f2ed212190dfff154af` |
| Citation | Smith, J.W., Everhart, J.E., Dickson, W.C., Knowler, W.C., & Johannes, R.S. (1988). Using the ADAP learning algorithm to forecast the onset of diabetes mellitus. Proceedings of the Symposium on Computer Applications and Medical Care, 261-265. |
| Rows, columns on arrival | 768 rows, 9 columns, no header row |

`download.py` stops if `data/raw/pima.csv` already exists, and exits with an error if the
downloaded file is not 768 × 9. The source file has no header row, so the script adds the
nine column names, the same way the notebook's first cell does. It prints the SHA-256 of
the source file, so a re-download can be compared with the value above.

In five columns (Glucose, BloodPressure, SkinThickness, Insulin, BMI) a zero cannot be a
real measurement. The notebook reads those zeros as missing, as in Week 8. The raw file is
never edited.

## AI assistance

Claude (Anthropic) was used in a supporting role, as a coding assistant: it explained each
exercise, provided worked solutions that I used while writing this version, checked the
notebook against the expected outputs, and helped write the repository files
(`src/download.py`, `Makefile`, this README). I went through the notebook exercise by
exercise.
