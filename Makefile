MAXLINELENGTH=120

build:
	docker-compose -f docker-compose.test.yml down --remove-orphans
	docker-compose -f docker-compose.test.yml build
	docker-compose -f docker-compose.test.yml up -d

restart:
	docker-compose -f docker-compose.test.yml restart card

watch-card:
	docker-compose -f docker-compose.test.yml logs -f card

watch:
	docker-compose -f docker-compose.test.yml logs -f

bash:
	docker-compose -f docker-compose.test.yml exec card bash

fix:
	docker-compose -f docker-compose.test.yml exec card autopep8 --in-place -a --max-line-length $(MAXLINELENGTH) -r /app

lint:
	docker-compose -f docker-compose.test.yml exec card touch __init__.py
	docker-compose -f docker-compose.test.yml exec card pylint -j 4 \
		/app --rcfile=.pylintrc --output-format=colorized || \
		docker-compose -f docker-compose.test.yml exec card pylint-exit --error-fail --warn-fail --refactor-fail --convention-fail $$?
	docker-compose -f docker-compose.test.yml exec card rm -f ./__init__.py

test-unit: lint
	docker-compose -f docker-compose.test.yml exec card pytest tests/unit

test: test-unit
