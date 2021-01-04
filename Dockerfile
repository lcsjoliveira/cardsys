ARG VERSION=3.7
FROM 879473356390.dkr.ecr.sa-east-1.amazonaws.com/gypz-python:$VERSION
LABEL maintainer="Jailson Dias <jailson.dias@dmcard.com.br>"

ENV PYTHONPATH /app
WORKDIR /app
COPY Pipfile ./

RUN pipenv install --skip-lock --system

COPY . .

ENTRYPOINT python server.py
