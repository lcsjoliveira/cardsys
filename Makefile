ARGS=card
BASH=bash
ENVIRONMENT_TAG=staging
SAFE_LINT=true
UP_RABBIT=true
ROOT=/app
MAXLINELENGTH=120
CARD=docker-compose -f docker-compose.yml
CARD_DEV=-f docker-compose.dev.yml
DEV=true
DATABASE=transactions
COLLECTION=transactions
VERSION=3.7

stop:
	docker stop $$(docker ps -q) || true

stop-containers:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) stop $$ARGS

remove-containers: stop-containers
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) rm -f $$ARGS

update-images:
	docker login -u AWS -p $$(aws ecr get-login-password) 879473356390.dkr.ecr.sa-east-1.amazonaws.com || \
		$$(aws ecr get-login --no-include-email) || true
	docker pull 879473356390.dkr.ecr.sa-east-1.amazonaws.com/gypz-python:$(VERSION)
	docker pull 879473356390.dkr.ecr.sa-east-1.amazonaws.com/gypz-mock:$(ENVIRONMENT_TAG)
	docker pull 879473356390.dkr.ecr.sa-east-1.amazonaws.com/account:$(ENVIRONMENT_TAG)
	docker pull 879473356390.dkr.ecr.sa-east-1.amazonaws.com/auth:$(ENVIRONMENT_TAG)
	docker pull 879473356390.dkr.ecr.sa-east-1.amazonaws.com/notification:$(ENVIRONMENT_TAG)
	docker pull 879473356390.dkr.ecr.sa-east-1.amazonaws.com/contracts:$(ENVIRONMENT_TAG)

build:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) build --build-arg VERSION=$(VERSION)

up:
	$(CARD) up -d mock $(shell $(UP_RABBIT) && echo "rabbit-mq")
	$(CARD) exec mock sh await_mock_startup.sh
	$(shell $(UP_RABBIT) && echo "$(CARD) exec rabbit-mq rabbitmqctl await_startup")
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d $$ARGS

restart:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) restart $(ARGS)

watch:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) logs -f --tail=100 $(ARGS)

bash:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec $(ARGS) $(BASH)

fix:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card autopep8 --in-place -a --max-line-length $(MAXLINELENGTH) -r $(ROOT)

lint:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card touch __init__.py
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card pylint -j 4 $(ROOT) --rcfile=.pylintrc --output-format=colorized || \
		$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card pylint-exit --error-fail --warn-fail --refactor-fail --convention-fail $$? || $(SAFE_LINT)
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card rm -f ./__init__.py

coverage:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card pytest --cov-report html:cov_html --cov=./

test-unit:
ifeq ($(DEV), true)
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) stop mongo rabbit-mq redis account auth notification contracts
endif
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec card pytest tests
ifeq ($(DEV), true)
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d
endif

test: test-unit

get-collection:
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec mongo mongo $(DATABASE) --eval 'db.$(COLLECTION).find().pretty()'

rebuild-local-auth:
	make remove-containers ARGS=auth
	docker build -t 879473356390.dkr.ecr.sa-east-1.amazonaws.com/auth:$(ENVIRONMENT_TAG) ../authsys
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d auth

rebuild-local-account:
	make remove-containers ARGS=account
	docker build -t 879473356390.dkr.ecr.sa-east-1.amazonaws.com/account:$(ENVIRONMENT_TAG) ../accountsys
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d account

rebuild-local-notification:
	make remove-containers ARGS=notification
	docker build -t 879473356390.dkr.ecr.sa-east-1.amazonaws.com/notification:$(ENVIRONMENT_TAG) ../notificationsys
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d notification

rebuild-local-card:
	make remove-containers ARGS=card
	make build
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d card

rebuild-local-mock:
	make remove-containers ARGS=mock
	docker build -t 879473356390.dkr.ecr.sa-east-1.amazonaws.com/gypz-mock:$(ENVIRONMENT_TAG) ../mock
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d mock
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) exec mock await_mock
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) restart account auth card notification contracts

rebuild-local-contracts:
	make remove-containers ARGS=contracts
	docker build -t 879473356390.dkr.ecr.sa-east-1.amazonaws.com/contracts:$(ENVIRONMENT_TAG) ../contracts
	$(CARD) $(shell $(DEV) && echo $(CARD_DEV)) up -d contracts

circleci:
	circleci config process .circleci/config.yml > process.yml
	circleci local execute -c process.yml --job $$JOB
