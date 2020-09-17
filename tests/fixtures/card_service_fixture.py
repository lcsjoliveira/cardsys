""" Fixture with data to mock unit tests """


def mock_card_response():
    """ Mock dmcard card api response """
    return [
        {
            "card": "6048 **** **** 5777",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "B"
        },
        {
            "card": "6048 **** **** 3800",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "L"
        }
    ]


def mock_card_invoice_http_call():
    """ Mock dmcard api request with card transactions """
    return {
        "lancamentos": [
            {
                "dataLancamento": "22/10/2019",
                "descricao": "COMPRA NO PARCELADO (4/6)",
                "valor": 179.8,
                "cartao": "0148",
                "tipoLancamento": "D",
                "codigoFatura": "NULL"
            },
            {
                "dataLancamento": "22/10/2019",
                "descricao": "COMPRA NO PARCELADO (5/6)",
                "valor": 179.8,
                "cartao": "0148",
                "tipoLancamento": "D",
                "codigoFatura": "NULL"
            }]
    }


def mock_card_list_http_call():
    """ Mock dmcard api request with card list """
    return [
        {
            "card": "6048 **** **** 5777",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "B"
        },
        {
            "card": "6048 **** **** 3800",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "L"
        }
    ]
