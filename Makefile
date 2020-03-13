DOTENV=.env
MAXLINELENGTH=120

build-image:
	docker image build --tag makefile_card_image . --no-cache

remove:
	docker container rm -f makefile_card || exit 0
	docker network rm makefile_card_network || exit 0

build-dep: remove
	docker network create --driver bridge makefile_card_network || exit 0
	sleep 1

have-dotenv:
	test -f $(DOTENV) || (echo "$(DOTENV) does not exist, create it and try again" && exit 1)

build: have-dotenv build-dep build-image
	docker container run --env-file .env \
		--name makefile_card -d \
		--network=makefile_card_network \
		--mount type=bind,src=$(shell pwd),dst=/app \
		makefile_card_image
	sleep 3


restart:
	docker container stop makefile_card || (echo "container not found, use make build before this" && exit 1)
	docker container start makefile_card

fix:
	docker container exec makefile_card autopep8 --in-place -a --max-line-length $(MAXLINELENGTH) -r /app \
		|| (echo "container not found, use make build before this" && exit 1)

lint:
	docker container exec makefile_card touch __init__.py || (echo "container not found, use make build before this" && exit 1)
	docker container exec makefile_card pylint -j 4 /app --rcfile=.pylintrc --output-format=colorized || \
		docker container exec makefile_card pylint-exit --convention-fail $$?
	docker container exec makefile_card rm -f ./__init__.py

test-unit:
	docker container exec makefile_card pytest tests || (echo "container not found, use make build before this" && exit 1)

watch:
	docker container logs -f makefile_card || (echo "container not found, use make build before this" && exit 1)
