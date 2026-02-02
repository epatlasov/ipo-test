.PHONY: install test build clean

install:
	uv sync

test:
	uv run pytest -v

build: clean
	mkdir -p build/package
	uv export --no-hashes --no-dev -o build/requirements.txt
	uv pip install --target build/package -r build/requirements.txt
	cp src/*.py build/package/
	cd build/package && zip -r ../lambda.zip .
	@echo "Lambda package created: build/lambda.zip"

clean:
	rm -rf build/
	rm -rf .pytest_cache/
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
