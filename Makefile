# Preklad a publikace ucebniho textu Matematika
SCRIPTS = scripts
BUILD   = _build
TAG2026 = matematika-2026

.PHONY: all install html html2026 pdf upload serve clean help

help:
	@echo "make install - instalace balicku do aktivniho conda/mamba prostredi"
	@echo "make html    - preklad webu do $(BUILD)/html"
	@echo "make html2026 - preklad webu ve stavu tagu $(TAG2026) do $(BUILD)/html2026"
	@echo "make pdf     - preklad PDF (scripts/Matematika.pdf)"
	@echo "make all     - html + pdf"
	@echo "make upload  - html a publikace na GitHub Pages (gh-pages)"
	@echo "make serve   - lokalni nahled webu na http://localhost:8000"
	@echo "make clean   - smazani $(BUILD) a pomocnych souboru LaTeXu"

all: html pdf

# Skripty se spousteji z adresare scripts (pouzivaji relativni cesty).
install:
	cd $(SCRIPTS) && bash packages.sh

html:
	cd $(SCRIPTS) && bash build.sh

# Stav s tagem se naklonuje do docasneho adresare, pracovni kopie se nemeni.
html2026:
	rm -rf $(BUILD)/html2026
	mkdir -p $(BUILD)
	tmp=$$(mktemp -d) && trap 'rm -rf "$$tmp"' EXIT && \
	git -c advice.detachedHead=false clone -q --branch $(TAG2026) . "$$tmp/matematika" && \
	(cd "$$tmp/matematika/$(SCRIPTS)" && bash build.sh) && \
	cp -r "$$tmp/matematika/$(BUILD)/html" $(BUILD)/html2026

pdf:
	cd $(SCRIPTS) && bash build_latex.sh

upload: html
	cd $(SCRIPTS) && bash upload.sh

serve:
	python3 -m http.server -d $(BUILD)/html 8000

clean:
	rm -rf $(BUILD)
	find . -path ./.git -prune -o -type f \( -name '*.aux' -o -name '*.log' -o -name '*.fls' \
		-o -name '*.fdb_latexmk' -o -name '*.cb' -o -name '*.cb2' -o -name '*.out' -o -name '*.toc' \) -print -delete
