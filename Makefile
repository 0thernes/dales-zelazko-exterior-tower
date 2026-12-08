.PHONY: verify paper
verify:
	python -B -m unittest discover -s tests -v
	python tools/agent_context.py --check
	python tools/verify.py --rust
	python tools/singlet_check.py
	python tools/tensor_check.py

paper:
	tectonic paper/tower.tex
	tectonic -X compile papers/generator-changes/generator-changes.tex
