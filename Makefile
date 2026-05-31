.PHONY: install migrate test lint run

install:
	python -m pip install -r requirements/dev.txt

migrate:
	python manage.py migrate

test:
	pytest

lint:
	ruff check .

run:
	python manage.py runserver
