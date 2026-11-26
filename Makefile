.PHONY: rebuild fetch normalize validate generate report clean

rebuild:
	bash scripts/rebuild.sh

fetch:
	bash scripts/rebuild.sh fetch

normalize:
	bash scripts/rebuild.sh normalize

validate:
	bash scripts/rebuild.sh validate

generate:
	bash scripts/rebuild.sh generate

report:
	bash scripts/rebuild.sh report

clean:
	rm -f data/normalized/*.json
	rm -f data/canonical/boards/*.json data/canonical/mcus/*.json
	rm -rf gen/pinout gen/kicad dxf
