# Download the Pima diabetes file once and never overwrite it.
import hashlib
import os
import sys
from io import BytesIO
from urllib.request import urlopen

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
COLS = ["Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
        "Insulin", "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"]

path = sys.argv[1] if len(sys.argv) > 1 else "data/raw/pima.csv"

if os.path.exists(path):
    print(path, "already exists, not downloading again.")
    sys.exit(0)

content = urlopen(DATA_URL).read()
sha = hashlib.sha256(content).hexdigest()

# The source file has no header row, so the column names are added here,
# the same way the notebook's first cell does it.
df = pd.read_csv(BytesIO(content), header=None, names=COLS)

# The source has 768 patients and 9 columns
if df.shape != (768, 9):
    sys.exit("Wrong shape, expected (768, 9)")

os.makedirs(os.path.dirname(path), exist_ok=True)
df.to_csv(path, index=False)
print("Downloaded", path, "shape:", df.shape, "sha256 of the source file:", sha)
