""" Fixture with data to mock unit tests """


def mock_card_response():
    """ Mock dmcard card api response """
    return [
        {
            "account_id": 2618783,
            "id": "2618783:7778798",
            "created_at": "2020-11-20T00:00:00",
            "expiration_date": "1125",
            "card_type": "PL",
            "is_provisional": False,
            "provisional_card_link": "https://www.cachemonet.com",
            "client_status": "L",
            "client_status_reason": 8,
            "invoice_expiration_date": "11/06",
            "closing_invoice_date": "27/05",
            "card": "6048 **** **** 5777",
            "better_shop_day": 14,
            "total_limit": 550.00,
            "used_limit": 27.89,
            "company_id": 24,
            "company_name": "FARMACONDE",
            "status": "B"
        },
        {
            "account_id": 2618783,
            "id": "2618783:7778798",
            "created_at": "2020-11-20T00:00:00",
            "expiration_date": "1125",
            "card_type": "PL",
            "is_provisional": False,
            "provisional_card_link": "https://www.cachemonet.com",
            "client_status": "L",
            "client_status_reason": 8,
            "invoice_expiration_date": "11/06",
            "closing_invoice_date": "27/05",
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
        "account_id": 2618783,
        "created_at": "2020-11-20T00:00:00",
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "1439542:2101826",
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
        "account_id": 2618783,
        "created_at": "2020-11-20T00:00:00",
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "1439542:2101829",
        "card": "6048 **** **** 3800",
        "better_shop_day": 14,
        "total_limit": 550.00,
        "used_limit": 27.89,
        "company_id": 25,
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
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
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
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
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
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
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
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "B",
        "client_status": "L",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

CARD_LIST_CLIENT_J = [
    {
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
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

CARD_LIST_CLIENT_C = [
    {
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "445324:4533765",
        "card": "1233 **** **** 5566",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 25,
        "total_limit": 8000,
        "used_limit": 3003,
        "company_id": 525,
        "company_name": "DMCARD MASTERCARD",
        "status": "L",
        "client_status": "C",
        "client_status_reason": 100,
        "is_provisional": False,
        "expiration_date": "1227"
    }
]

CARD_LIST_CLIENT_U = [
    {
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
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
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250",
        "client_status": "A"
    }
]

CARD_LIST_OTHER_CLIENTS = [
    {
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "2550567:4533765",
        "card": "9955 **** **** 6519",
        "created_at": "2021-02-10T15:01:25.939Z",
        "better_shop_day": 6,
        "total_limit": 800,
        "used_limit": 300,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "Y",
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


INVOICE_CARDS = [
    {
        "account_id": 2618783,
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "8036014:9984008",
        "card": "2228 **** **** 0000",
        "created_at": "2020-08-19T14:44:28.027",
        "better_shop_day": 28,
        "total_limit": 800.00,
        "used_limit": 477.20,
        "company_id": 310,
        "company_name": "COLABORADORES DMCARD MASTERCARD",
        "status": "L",
        "expiration_date": "0823",
        "card_type": "MC",
        "is_provisional": False,
        "provisional_card_link": "https://www.dmcardweb.com.br/siscred/webassociadosconfirmacoes/cartaoProvisorio.aspx",
        "client_status": "L",
        "client_status_reason": 1
    }
]

CARD_LIST_CLIENT_Q = [
    {
        "account_id": 2618783,
        "card_type": "PL",
        "provisional_card_link": "https://www.cachemonet.com",
        "invoice_expiration_date": "11/06",
        "closing_invoice_date": "27/05",
        "id": "8350367:2533563",
        "card": "7733 **** **** 4137",
        "created_at": "2021-04-09T15:01:25.939Z",
        "better_shop_day": 8,
        "total_limit": 600,
        "used_limit": 100,
        "company_id": 525,
        "company_name": "DISCO SUPERMERCADOS",
        "status": "L",
        "client_status": "Q",
        "client_status_reason": 9,
        "is_provisional": False,
        "expiration_date": "1250"
    }
]

DETAILS_EXPECTED = {
    # 'ecoinvoice': {
    #     'digital_company': False,
    #     'active': True
    # },
    'blocked_password': False,
    'contact': {
        'phone': '2799*****97',
        'email': 'and************@gm***.com'
    }
}
