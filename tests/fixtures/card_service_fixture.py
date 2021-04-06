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


CARD_LIST = [
    {
        "card": "6048 **** **** 5777",
        "better_shop_day": 14,
        "total_limit": 550.00,
        "used_limit": 27.89,
        "company_id": 24,
        "company_name": "FARMACONDE",
        "status": "B",
        "client_status": "Q",
        "client_status_reason": 100,
        "is_provisional": False,
        "expiration_date": "1250"
    },
    {
        "card": "6048 **** **** 3800",
        "better_shop_day": 14,
        "total_limit": 550.00,
        "used_limit": 27.89,
        "company_id": 24,
        "company_name": "FARMACONDE",
        "status": "L",
        "client_status": "Q",
        "client_status_reason": 100,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_Q_100 = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status": "Q",
        "client_status_reason": 100,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_Q_102 = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status": "Q",
        "client_status_reason": 102,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_Q_103 = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status": "Q",
        "client_status_reason": 103,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_B = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "B",
        "client_status": "Q",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_J = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status": "J",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_U = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "B",
        "client_status": "U",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_L = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status": "Q",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250",
        "client_status": "A"
    }
]

CARD_LIST_OTHER_CLIENTS = [
    {
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "Y",
        "client_status": "Q",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250",
        "client_status": "A",
        "client_status_reason": 9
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
