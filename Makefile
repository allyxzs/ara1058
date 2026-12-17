.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1058 demo
grafico:
	./bin/ara1058 grafico assets/grafico.svg
serve:
	./bin/ara1058 serve
assets:
	python3 tools/make_assets.py
	./bin/ara1058 grafico assets/grafico.svg
check: test
	./bin/ara1058 grafico /tmp/ara1058-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1058-grafico-check.svg
	./bin/ara1058 demo > /dev/null
	./bin/ara1058 analyze exemplo/lotes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
