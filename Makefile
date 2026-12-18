all: test build

install: 
	pip install -r requirements.txt

test: 
	python -m unittest discover -s tests -p '*test.py'

build: 
	python setup.py build

.PHONY: all install test build