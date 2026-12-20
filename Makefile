QUARTO ?= quarto
PYTHON ?= python3

LATEX_REF_DOC = --template /assets/basic.tex

PANDOC_CALL = docker run --rm \
	--volume "`pwd`:/data" \
	--volume "$(shell readlink -f ./assets)":/assets/ \
	--user $(shell id -u):$(shell id -g) \
	pandoc/ubuntu-latex

SRC_SLIDES_DIR := slides
OUT_DIR := _site
SLIDES_DIR := $(OUT_DIR)/slides
SLIDES_QMD := $(shell find $(SRC_SLIDES_DIR) -type f -name '*.qmd' 2>/dev/null)
SLIDES_HTML := $(patsubst $(SRC_SLIDES_DIR)/%.qmd,$(SLIDES_DIR)/%.html,$(SLIDES_QMD))
SLIDES_PDF := $(SLIDES_HTML:.html=.pdf)

.PHONY: help site-fast site pdfs output-pdfs all test clean

help:
	@echo "Targets: site, pdfs, all, test, clean"

# --- Website and slides (Quarto) ---

site-fast:
	$(QUARTO) render --no-clean

site: site-fast

# One command to build everything (site + slide PDFs)
all: site output-pdfs

test:
	$(PYTHON) -m unittest discover -s tests

clean:
	rm -rf $(OUT_DIR) _freeze _pdf-tmp .quarto

# --- Slide PDFs (Decktape; from fs-ise/teaching-repository-template) ---

pdfs: $(SLIDES_PDF)

$(SLIDES_DIR)/%.pdf: $(SRC_SLIDES_DIR)/%.qmd _quarto.yml scripts/decktape.sh
	@mkdir -p $(SLIDES_DIR)
	$(QUARTO) render $< --profile pdf --output-dir $(abspath _pdf-tmp)
	@mv _pdf-tmp/slides/$*.html $(SLIDES_DIR)/$*-pdf.html
	@python3 -m http.server 8000 --directory _site >/tmp/quarto-template-http.log 2>&1 & echo $$! > .server.pid
	@sleep 2; ./scripts/decktape.sh "http://localhost:8000/slides/$*-pdf.html" "$@"; status=$$?; kill $$(cat .server.pid); rm -f .server.pid $(SLIDES_DIR)/$*-pdf.html; rm -rf _pdf-tmp; exit $$status

# PDFs under the former Marp URLs (output/*.pdf); the HTML redirects are in output/
output-pdfs: pdfs
	mkdir -p $(OUT_DIR)/output
	cp $(SLIDES_PDF) $(OUT_DIR)/output/
