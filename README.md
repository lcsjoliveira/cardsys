
# CardSys
  
Micro service to provide card information to digital account
# Getting Started

> $ sudo docker-compose up

# Prerequisites

What you need to go
```
Docker
Docker-compose
```

# Installing

Install docker
> $ sudo apt-get install docker-ce docker-ce-cli containerd.io

And then installing docker-compose
> $ sudo curl - L "https://github.com/docker/compose/releases/download/1.23.1/docker-compose-$(uname -s)-$(uname -m)" - o / usr/local/bin/docker-compose

Before installing Docker you may need to run the apt-get update
> $ sudo apt-get update

# Running the tests

# Unit tests

Unit tests will test Payment and Validate Class. They're responsible for validanting, searching the pill and pay it.
```
pytest - s
```

# And coding style tests

It keep code on PEP8 requirements

```
pylint
```

# Deployment

Add additional notes about how to deploy this on a live system

# Built With

* [Starlette](https://www.starlette.io/) - The web framework used
* [Pipenv](https://github.com/pypa/pipenv) - Enviroment Management
* [Pytest](https://docs.pytest.org/en/latest/) - Test framework used

# Authors

**Mateus Souza** - *Initial work* - [Github](https://github.com/mateusmsouza)

See also the list of [contributors](https://github.com/gypz/cardsys/graphs/contributors) who participated in this project.