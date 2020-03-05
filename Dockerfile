FROM 879473356390.dkr.ecr.sa-east-1.amazonaws.com/gypz-python:3.7
LABEL maintainer="Mateus Souza <mateus.souza@dmcard.com.br>"

COPY . /app
WORKDIR /app
RUN mkdir logs || exit 0

RUN pip install pipenv && pipenv install --skip-lock --system

ENTRYPOINT python server.py