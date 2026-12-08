.DEFAULT_GOAL := verify
.PHONY: verify lint paper tower-paper generator-paper lamplighter-paper affine-paper

lint:
	ruff check --target-version py39 src tests tools examples
verify:
	python -B tools/check_campaign.py
	python -B -m unittest discover -s tests -v
	python tools/agent_context.py --check
	python tools/verify.py --rust
	python tools/singlet_check.py
	python tools/tensor_check.py
	python -B tools/check_affine_gram.py
	python -B tools/check_affine_endpoint.py
	python -B tools/check_lamplighter.py
	python -B tools/check_marginals.py
	python -B tools/check_principal_ideals.py
	python -B tools/check_matrix_pencil.py
	python -B tools/check_second_stage.py
	python -B tools/check_five_dimensional.py
	python -B examples/word_powers.py

paper: tower-paper generator-paper lamplighter-paper affine-paper

tower-paper: export SOURCE_DATE_EPOCH = 1796688000
tower-paper:
	tectonic paper/tower.tex

generator-paper: export SOURCE_DATE_EPOCH = 1796716800
generator-paper:
	tectonic -X compile papers/generator-changes/generator-changes.tex

lamplighter-paper: export SOURCE_DATE_EPOCH = 1796688000
lamplighter-paper:
	tectonic -X compile papers/lamplighter/lamplighter.tex

affine-paper: export SOURCE_DATE_EPOCH = 1796716800
affine-paper:
	tectonic -X compile papers/affine-endpoint/affine-endpoint.tex
