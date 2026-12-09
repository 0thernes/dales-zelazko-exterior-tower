.DEFAULT_GOAL := verify
.PHONY: verify lint paper tower-paper generator-paper lamplighter-paper affine-paper spin-paper collisions-paper log-moments-paper pi-paper quiver-papers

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
	python -B tools/check_spin_spectrum.py
	python -B tools/check_block_repair.py
	python -B tools/check_free_packets.py
	python -B tools/check_affine_collisions.py
	python -B tools/check_jensen_limit.py
	python -B tools/check_poisson_tail.py
	python -B tools/check_quiver_growth.py
	python -B tools/check_quiver_realization.py
	python -B tools/check_quiver_identities.py
	python -B tools/check_local_grading.py
	python -B tools/check_regular_monomials.py
	python -B tools/check_principal_ideals.py
	python -B tools/check_matrix_pencil.py
	python -B tools/check_second_stage.py
	python -B tools/check_five_dimensional.py
	python -B examples/word_powers.py

paper: tower-paper generator-paper lamplighter-paper affine-paper spin-paper collisions-paper log-moments-paper pi-paper quiver-papers cardinals-paper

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

spin-paper: export SOURCE_DATE_EPOCH = 1796716800
spin-paper:
	tectonic -X compile paper/spin-spectrum.tex

collisions-paper: export SOURCE_DATE_EPOCH = 1796716800
collisions-paper:
	tectonic -X compile paper/affine-collisions.tex

log-moments-paper: export SOURCE_DATE_EPOCH = 1796716800
log-moments-paper:
	tectonic -X compile paper/affine-log-moments.tex

pi-paper: export SOURCE_DATE_EPOCH = 1796716800
pi-paper:
	tectonic -X compile paper/pi-maximal-ideals.tex

quiver-papers: export SOURCE_DATE_EPOCH = 1796716800
quiver-papers:
	tectonic -X compile paper/quiver-dichotomy.tex
	tectonic -X compile paper/infinite-quiver-identities.tex
	tectonic -X compile paper/locally-graded-quivers.tex
	tectonic -X compile paper/regular-monomial-embeddings.tex

cardinals-paper: export SOURCE_DATE_EPOCH = 1796716800
cardinals-paper:
	tectonic -X compile paper/ideal-generator-cardinals.tex
