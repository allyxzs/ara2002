.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2002 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2002 demo
grafico:
	./bin/ara2002 grafico assets/grafico.svg
serve:
	./bin/ara2002 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2002 grafico /tmp/ara2002-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2002-grafico-check.svg
	./bin/ara2002 demo > /dev/null
	./bin/ara2002 route exemplo/entrada.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
