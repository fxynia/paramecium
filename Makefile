PY  := .venv/bin/python
PIP := .venv/bin/pip

.PHONY: help setup check test clean

help:
	@echo "make setup  创建/重建 .venv、安装 requirements.txt，并以可编辑模式安装本包"
	@echo "make check  环境自检（导入并打印版本）"
	@echo "make test   运行 pytest"
	@echo "make clean  清 __pycache__ / .pytest_cache（不动 .venv 与 runs/）"

setup:
	python3 -m venv .venv
	$(PIP) install -q -U pip
	$(PIP) install -q -r requirements.txt
	$(PIP) install -q -e .

check:
	$(PY) -c "import numpy, scipy, matplotlib; print('numpy', numpy.__version__); print('scipy', scipy.__version__); print('matplotlib', matplotlib.__version__)"

test:
	$(PY) -m pytest -q

clean:
	find . -path ./.venv -prune -o -name __pycache__ -type d -print0 | xargs -0 -r rm -rf
	rm -rf .pytest_cache
