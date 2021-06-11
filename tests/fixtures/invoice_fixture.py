CARD = {'card': '2228 **** **** 0000'}
DMCARD_TRANSACTIONS = [
    {
        "dataLancamento": "16/09/2020",
        "descricao": "FATURA ANTERIOR",
        "valor": 82.55,
        "cartao": "",
        "tipoLancamento": "D",
        "codigoFatura": "58469061"
    },
    {
        "dataLancamento": "20/08/2020",
        "descricao": "COMPRA NO PARCELADO (2/2)",
        "valor": 70.48,
        "cartao": "7382",
        "tipoLancamento": "D",
        "codigoFatura": "58469061"
    },
    {
        "dataLancamento": "02/09/2020",
        "descricao": "PAGAMENTOS EFETUADOS",
        "valor": 82.55,
        "cartao": "7382",
        "tipoLancamento": "C",
        "codigoFatura": "58469061"
    },
    {
        "dataLancamento": "02/09/2020",
        "descricao": "COMPRA",
        "valor": 44.01,
        "cartao": "7382",
        "tipoLancamento": "D",
        "codigoFatura": "58469061"
    },
    {
        "dataLancamento": "09/09/2020",
        "descricao": "COMPRA",
        "valor": 18.33,
        "cartao": "7382",
        "tipoLancamento": "D",
        "codigoFatura": "58469061"
    }
]

DMCARD_TRANSACTIONS_PARSED = [
    {
        **CARD,
        "type": "d",
        "description": "FATURA ANTERIOR",
        "value": 82.55,
        "invoice_code": "58469061",
        "date": "16/09/2020",
    },
    {
        **CARD,
        "type": "d",
        "description": "COMPRA NO PARCELADO (2/2)",
        "value": 70.48,
        "invoice_code": "58469061",
        "date": "20/08/2020"
    },
    {
        **CARD,
        "type": "c",
        "description": "PAGAMENTOS EFETUADOS",
        "value": 82.55,
        "invoice_code": "58469061",
        "date": "02/09/2020"
    },
    {
        **CARD,
        "type": "d",
        "description": "COMPRA",
        "value": 44.01,
        "invoice_code": "58469061",
        "date": "02/09/2020"
    },
    {
        **CARD,
        "type": "d",
        "description": "COMPRA",
        "value": 18.33,
        "invoice_code": "58469061",
        "date": "09/09/2020"
    }
]

DMCARD_INVOICES_RESPONSE = [
    {
        "lancamentos": [
            {
                "dataLancamento": "16/08/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 71.11,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "57670687"
            },
            {
                "dataLancamento": "20/08/2020",
                "descricao": "COMPRA NO PARCELADO (1/2)",
                "valor": 70.48,
                "cartao": "7382",
                "tipoLancamento": "D",
                "codigoFatura": "57670687"
            },
            {
                "dataLancamento": "20/08/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 71.11,
                "cartao": "7382",
                "tipoLancamento": "C",
                "codigoFatura": "57670687"
            },
            {
                "dataLancamento": "01/09/2020",
                "descricao": "ANUIDADE REDUZIDA (ECOFATURA)",
                "valor": 8.90,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "57670687"
            },
            {
                "dataLancamento": "01/09/2020",
                "descricao": "ENCARGOS DE ROTATIVO",
                "valor": 1.66,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "57670687"
            },
            {
                "dataLancamento": "01/09/2020",
                "descricao": "JUROS DE MORA",
                "valor": 0.09,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "57670687"
            },
            {
                "dataLancamento": "01/09/2020",
                "descricao": "MULTA DE MORA",
                "valor": 1.42,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "57670687"
            }
        ],
        "totalLancamentos": 7,
        "linhaDigitavel": "23792.37304 40012.192460 64000.852406 1 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7MTszNjQwNjU2OzU3NjcwNjg3OzgzMzIwO1M7MTM7TjswNS8wNC8yMDIxIDAwOjAwOjAw",
        "totalJaPago": 82.55,
        "totalPagar": 82.55,
        "minimoPagar": 24.76,
        "totalVencer": 70.48,
        "layoutTipo": 1,
        "cod_Fatura": 57670687,
        "vencimento": "2020-09-16T00:00:00",
        "fechado": "S"
    },
    None,
    None,
    None
]

DMCARD_INVOICES_RESPONSE_PARSED = [
    {
        'total': 82.55,
        'paid': 82.55,
        'minimum': 24.76,
        'amount_due': 0.0,
        'status': 'paid',
        'digitable': '23792373044001219246064000852406100000000000000',
        'due_date': '16/09/2020',
        'closing_invoice_date': '01/09/2020',
        'invoice_code': '57670687',
        'pdf_url': "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF"
                   ".ashx?p=MTQ7MTszNjQwNjU2OzU3NjcwNjg3OzgzMzIwO1M7MTM7TjswNS8wNC8yMDIxIDAwOjAwOjAw",
        'transactions': [
            {
                **CARD,
                'type': 'd',
                'description': 'FATURA ANTERIOR',
                'value': 71.11,
                'invoice_code': '57670687',
                'date': '16/08/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'COMPRA NO PARCELADO (1/2)',
                'value': 70.48,
                'invoice_code': '57670687',
                'date': '20/08/2020'
            },
            {
                **CARD,
                'type': 'c',
                'description': 'PAGAMENTOS EFETUADOS',
                'value': 71.11,
                'invoice_code': '57670687',
                'date': '20/08/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'ANUIDADE REDUZIDA (ECOFATURA)',
                'value': 8.9,
                'invoice_code': '57670687',
                'date': '01/09/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'ENCARGOS DE ROTATIVO',
                'value': 1.66,
                'invoice_code': '57670687',
                'date': '01/09/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'JUROS DE MORA',
                'value': 0.09,
                'invoice_code': '57670687',
                'date': '01/09/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'MULTA DE MORA',
                'value': 1.42,
                'invoice_code': '57670687',
                'date': '01/09/2020'
            }
        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/08/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/07/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/06/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/05/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/04/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/03/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/02/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/01/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/12/2019',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/11/2019',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/10/2019',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/09/2019',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    }
]

DMCARD_INVOICES_RESPONSE_REVOLVED = [
    {
        "lancamentos": [
            {
                "dataLancamento": "08/12/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 693.52,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "23/11/2020",
                "descricao": "AmazonPrimeBR         ",
                "valor": 9.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "27/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 59.94,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "27/11/2020",
                "descricao": "DOAÇÃO",
                "valor": 15.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "30/11/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 16.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "01/12/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 91.10,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "03/12/2020",
                "descricao": "CARNES PANAMBY LTDA   ",
                "valor": 116.70,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "04/12/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 229.12,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "11/12/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 14.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "13/12/2020",
                "descricao": "Amazon-Marketplace    ",
                "valor": 55.20,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "17/12/2020",
                "descricao": "DROGASIL 2540         ",
                "valor": 133.80,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "ENCARGOS DE ROTATIVO",
                "valor": 135.85,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "JUROS DE MORA",
                "valor": 7.17,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "MULTA DE MORA",
                "valor": 13.87,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "TARIFA DE ACIONAMENTO",
                "valor": 4.99,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            }
        ],
        "totalLancamentos": 16,
        "linhaDigitavel": "12345.67890 20100.000106 04493.001012 1 00000000000000",
        "linkPagamento": "",
        "totalJaPago": 1673.19,
        "totalPagar": 1673.19,
        "minimoPagar": 501.96,
        "totalVencer": 376.15,
        "layoutTipo": 2,
        "cod_Fatura": 12345678,
        "vencimento": "2021-01-08T00:00:00",
        "fechado": "S",
        "mesano": "122020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/11/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 3459.97,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "30/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 100.79,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "31/10/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 16.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "03/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 141.65,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "09/11/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 3459.97,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "11/11/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 14.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "16/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 140.64,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            },
            {
                "dataLancamento": "20/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 203.41,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "12345678"
            }
        ],
        "totalLancamentos": 9,
        "linhaDigitavel": "12345.67890 20100.000098 84981.501012 2 00000000000000",
        "linkPagamento": "",
        "totalJaPago": 0.00,
        "totalPagar": 693.52,
        "minimoPagar": 208.06,
        "totalVencer": 451.38,
        "layoutTipo": 2,
        "cod_Fatura": 12345678,
        "vencimento": "2020-12-08T00:00:00",
        "fechado": "S",
        "mesano": "112020"
    }
]

EXPECTED_INVOICES_REVOLVED_RESULT = [
    {
        'total': 1673.19,
        'paid': 1673.19,
        'minimum': 501.96,
        'amount_due': 0.0,
        'status': 'paid',
        'digitable': '12345678902010000010604493001012100000000000000',
        'due_date': '08/01/2021',
        'closing_invoice_date': '24/12/2020',
        'invoice_code': '12345678',
        'pdf_url': '',
        'transactions': [
            {
                **CARD,
                'type': 'd',
                'description': 'FATURA ANTERIOR',
                'value': 693.52,
                'invoice_code': '12345678',
                'date': '08/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon.com.br         ',
                'value': 75.23,
                'invoice_code': '12345678',
                'date': '09/08/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'AmazonPrimeBR         ',
                'value': 9.9,
                'invoice_code': '12345678',
                'date': '23/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 59.94,
                'invoice_code': '12345678',
                'date': '27/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'DOAÇÃO',
                'value': 15.0,
                'invoice_code': '12345678',
                'date': '27/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon.com.br Digital ',
                'value': 16.9,
                'invoice_code': '12345678',
                'date': '30/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 91.1,
                'invoice_code': '12345678',
                'date': '01/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'CARNES PANAMBY LTDA   ',
                'value': 116.7,
                'invoice_code': '12345678',
                'date': '03/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 229.12,
                'invoice_code': '12345678',
                'date': '04/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon.com.br Digital ',
                'value': 14.9,
                'invoice_code': '12345678',
                'date': '11/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon-Marketplace    ',
                'value': 55.2,
                'invoice_code': '12345678',
                'date': '13/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'DROGASIL 2540         ',
                'value': 133.8,
                'invoice_code': '12345678',
                'date': '17/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'ENCARGOS DE ROTATIVO',
                'value': 135.85,
                'invoice_code': '12345678',
                'date': '24/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'JUROS DE MORA',
                'value': 7.17,
                'invoice_code': '12345678',
                'date': '24/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'MULTA DE MORA',
                'value': 13.87,
                'invoice_code': '12345678',
                'date': '24/12/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'TARIFA DE ACIONAMENTO',
                'value': 4.99,
                'invoice_code': '12345678',
                'date': '24/12/2020'
            }
        ]
    },
    {
        'total': 693.52,
        'paid': 0.0,
        'minimum': 208.06,
        'amount_due': 693.52,
        'status': 'revolved',
        'digitable': '12345678902010000009884981501012200000000000000',
        'due_date': '08/12/2020',
        'closing_invoice_date': '23/11/2020',
        'invoice_code': '12345678',
        'pdf_url': '',
        'transactions': [
            {
                **CARD,
                'type': 'd',
                'description': 'FATURA ANTERIOR',
                'value': 3459.97,
                'invoice_code': '12345678',
                'date': '08/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon.com.br         ',
                'value': 75.23,
                'invoice_code': '12345678',
                'date': '09/08/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 100.79,
                'invoice_code': '12345678',
                'date': '30/10/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon.com.br Digital ',
                'value': 16.9,
                'invoice_code': '12345678',
                'date': '31/10/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 141.65,
                'invoice_code': '12345678',
                'date': '03/11/2020'
            },
            {
                **CARD,
                'type': 'c',
                'description': 'PAGAMENTOS EFETUADOS',
                'value': 3459.97,
                'invoice_code': '12345678',
                'date': '09/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'Amazon.com.br Digital ',
                'value': 14.9,
                'invoice_code': '12345678',
                'date': '11/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 140.64,
                'invoice_code': '12345678',
                'date': '16/11/2020'
            },
            {
                **CARD,
                'type': 'd',
                'description': 'LJ 1722 PANAMBY       ',
                'value': 203.41,
                'invoice_code': '12345678',
                'date': '20/11/2020'
            }
        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/11/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/10/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/09/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/08/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/07/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/06/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/05/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/04/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/03/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/02/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    },
    {
        'total': 0.0,
        'paid': 0.0,
        'minimum': 0.0,
        'amount_due': 0.0,
        'status': 'closed',
        'digitable': '',
        'due_date': '01/01/2020',
        'closing_invoice_date': '',
        'invoice_code': '-1',
        'pdf_url': None,
        'transactions': [

        ]
    }
]

FAKE_INVOICE = {
    "total": 0.0,
    "paid": 0.0,
    "minimum": 0.0,
    "amount_due": 0.0,
    "status": "closed",
    "digitable": "",
    "due_date": "01/05/2017",
    "closing_invoice_date": "",
    "invoice_code": "-1",
    "pdf_url": None,
    "transactions": []
}
