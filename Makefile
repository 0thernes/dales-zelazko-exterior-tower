.PHONY: verify paper tower-paper generator-paper
verify:
	python -B -m unittest discover -s tests -v
	python tools/agent_context.py --check
	python tools/verify.py --rust
	python tools/singlet_check.py
	python tools/tensor_check.py

paper: tower-paper generator-paper

tower-paper: export SOURCE_DATE_EPOCH = 1796688000
tower-paper:
	tectonic paper/tower.tex

generator-paper: export SOURCE_DATE_EPOCH = 1796716800
generator-paper:
	tectonic -X compile papers/generator-changes/generator-changes.tex
