# DS5110 Week 9. Run everything with:  make all
PY       := python
RAW      := data/raw/pima.csv
NOTEBOOK := week09_sampling_inference.ipynb
REPORT   := output/week09_sampling_inference.html

.PHONY: all data clean

all: $(REPORT)

data: $(RAW)

$(RAW):
	$(PY) src/download.py $(RAW)

# Runs the notebook top to bottom and saves the result with all tables and plots.
$(REPORT): $(RAW) $(NOTEBOOK)
	mkdir -p output
	$(PY) -m nbconvert --to html --execute $(NOTEBOOK) --output-dir output --ExecutePreprocessor.timeout=600
	@echo "Notebook ran top to bottom. Result: $(REPORT)"

clean:
	rm -rf output
