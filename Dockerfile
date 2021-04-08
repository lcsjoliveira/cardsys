ARG VERSION=3.7
FROM 879473356390.dkr.ecr.sa-east-1.amazonaws.com/gypz-python:$VERSION
LABEL maintainer="Jailson Dias <jailson.dias@dmcard.com.br>"

ENV PYTHONPATH /app

WORKDIR /app
COPY pyproject.toml poetry.lock ./

RUN poetry install

COPY . .

ENTRYPOINT python server.py
