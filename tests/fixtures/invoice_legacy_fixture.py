TRANSACTIONS_INPUT = [
    {
        "CodFatura": 61955557,
        "Lancamento": "SALDO FATURA ANTERIOR",
        "Data": None,
        "Cartao": "",
        "Valor": 314.88,
        "Sinal": "+",
        "Status": "A",
        "LancamantoFuturo": "N"
    },
    {
        "CodFatura": 61955557,
        "Lancamento": "ANUIDADE REDUZIDA (ECOFATURA)",
        "Data": None,
        "Cartao": "",
        "Valor": 8.9,
        "Sinal": "+",
        "Status": "A",
        "LancamantoFuturo": "N"
    },
    {
        "CodFatura": 61955557,
        "Lancamento": "PAGAMENTOS EFETUADOS",
        "Data": "2021-01-21T04:00:22-03:00",
        "Cartao": "",
        "Valor": 314.88,
        "Sinal": "-",
        "Status": "A",
        "LancamantoFuturo": "N"
    },
    {
        "CodFatura": 61955557,
        "Lancamento": "COMPRA NO ROTATIVO",
        "Data": "2021-01-28T10:23:00-03:00",
        "Cartao": "",
        "Valor": 51.97,
        "Sinal": "+",
        "Status": "A",
        "LancamantoFuturo": "N"
    },
    {
        "CodFatura": 61955557,
        "Lancamento": "COMPRA NO ROTATIVO",
        "Data": "2021-01-28T10:41:00-03:00",
        "Cartao": "",
        "Valor": 203.01,
        "Sinal": "+",
        "Status": "A",
        "LancamantoFuturo": "N"
    }
]

TRANSACTIONS_OUTPUT = [
    {
        "type": "c",
        "description": "SALDO FATURA ANTERIOR",
        "value": 314.88,
        "invoice_code": 61955557,
        "date": None,
    },
    {
        "type": "c",
        "description": "ANUIDADE REDUZIDA (ECOFATURA)",
        "value": 8.9,
        "invoice_code": 61955557,
        "date": None
    },
    {
        "type": "d",
        "description": "PAGAMENTOS EFETUADOS",
        "value": 314.88,
        "invoice_code": 61955557,
        "date": "21/01/2021"
    },
    {
        "type": "c",
        "description": "COMPRA NO ROTATIVO",
        "value": 51.97,
        "invoice_code": 61955557,
        "date": "28/01/2021"
    },
    {
        "type": "c",
        "description": "COMPRA NO ROTATIVO",
        "value": 203.01,
        "invoice_code": 61955557,
        "date": "28/01/2021"
    }
]

INVOICES_RESPONSE = [
    {
        "TotalJaPago": 0,
        "LayoutTipo": -1,
        "Cod_Fatura": 0,
        "Vencimento": "2021-03-28T00:00:00",
        "TotalPagar": 263.88,
        "MinimoPagar": 0,
        "TotalVencer": 0,
        "Fechado": "A",
        "LinhaDigitavel": "23793.37302 90012.681640 19000.106500 8 00000000000191",
        "MovimentosFatura": [
            {
                "CodFatura": 0,
                "Lancamento": "SALDO FATURA ANTERIOR",
                "Data": None,
                "Cartao": "",
                "Valor": 314.88,
                "Sinal": "+",
                "Status": "A",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 0,
                "Lancamento": "ANUIDADE REDUZIDA (ECOFATURA)",
                "Data": None,
                "Cartao": "",
                "Valor": 8.9,
                "Sinal": "+",
                "Status": "A",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 0,
                "Lancamento": "PAGAMENTOS EFETUADOS",
                "Data": "2021-01-21T04:00:22-03:00",
                "Cartao": "",
                "Valor": 314.88,
                "Sinal": "-",
                "Status": "A",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 0,
                "Lancamento": "COMPRA NO ROTATIVO",
                "Data": "2021-01-28T10:23:00-03:00",
                "Cartao": "",
                "Valor": 51.97,
                "Sinal": "+",
                "Status": "A",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 0,
                "Lancamento": "COMPRA NO ROTATIVO",
                "Data": "2021-01-28T10:41:00-03:00",
                "Cartao": "",
                "Valor": 203.01,
                "Sinal": "+",
                "Status": "A",
                "LancamantoFuturo": "N"
            }
        ]
    },
    {
        "TotalJaPago": 314.88,
        "LayoutTipo": 2,
        "Cod_Fatura": 61955557,
        "Vencimento": "2021-01-28T00:00:00",
        "TotalPagar": 314.88,
        "MinimoPagar": 94.46,
        "TotalVencer": 0,
        "Fechado": "S",
        "LinhaDigitavel": "23793.37302 90012.681640 19000.106500 8 00000000000000",
        "MovimentosFatura": [
            {
                "CodFatura": 61955557,
                "Lancamento": "FATURA ANTERIOR",
                "Data": "2020-12-28T00:00:00-03:00",
                "Cartao": "",
                "Valor": 134.89,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61955557,
                "Lancamento": "COMPRA",
                "Data": "2020-12-23T00:00:00-03:00",
                "Cartao": "8426",
                "Valor": 149.78,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61955557,
                "Lancamento": "PAGAMENTOS EFETUADOS",
                "Data": "2020-12-23T00:00:00-03:00",
                "Cartao": "8426",
                "Valor": 134.89,
                "Sinal": "-",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61955557,
                "Lancamento": "COMPRA",
                "Data": "2020-12-31T00:00:00-03:00",
                "Cartao": "8426",
                "Valor": 156.2,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61955557,
                "Lancamento": "ANUIDADE REDUZIDA (ECOFATURA)",
                "Data": "2021-01-13T00:00:00-03:00",
                "Cartao": "0000",
                "Valor": 8.9,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            }
        ]
    },
    {
        "TotalJaPago": 134.89,
        "LayoutTipo": 1,
        "Cod_Fatura": 61033104,
        "Vencimento": "2020-12-28T00:00:00",
        "TotalPagar": 134.89,
        "MinimoPagar": 40.47,
        "TotalVencer": 0,
        "Fechado": "S",
        "LinhaDigitavel": "23793.37302 90012.681640 19000.106500 8 00000000000192",
        "MovimentosFatura": [
            {
                "CodFatura": 61033104,
                "Lancamento": "FATURA ANTERIOR",
                "Data": "2020-11-28T00:00:00-03:00",
                "Cartao": "",
                "Valor": 307.45,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61033104,
                "Lancamento": "PAGAMENTOS EFETUADOS",
                "Data": "2020-11-23T00:00:00-03:00",
                "Cartao": "8426",
                "Valor": 307.45,
                "Sinal": "-",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61033104,
                "Lancamento": "COMPRA",
                "Data": "2020-11-30T00:00:00-03:00",
                "Cartao": "8426",
                "Valor": 125.99,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            },
            {
                "CodFatura": 61033104,
                "Lancamento": "ANUIDADE REDUZIDA (ECOFATURA)",
                "Data": "2020-12-13T00:00:00-03:00",
                "Cartao": "0000",
                "Valor": 8.9,
                "Sinal": "+",
                "Status": "F",
                "LancamantoFuturo": "N"
            }
        ]
    }
]

INVOICES_OUTPUT = [
    {
        "total": 263.88,
        "paid": 0.0,
        "minimum": 0.0,
        "amount_due": 0.0,
        "status": "open",
        "digitable": "23793373029001268164019000106500800000000000191",
        "due_date": "28/03/2021",
        "invoice_code": 0,
        "transactions": [
            {
                "type": "c",
                "description": "SALDO FATURA ANTERIOR",
                "value": 314.88,
                "invoice_code": 0,
                "date": None
            },
            {
                "type": "c",
                "description": "ANUIDADE REDUZIDA (ECOFATURA)",
                "value": 8.9,
                "invoice_code": 0,
                "date": None
            },
            {
                "type": "d",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 314.88,
                "invoice_code": 0,
                "date": "21/01/2021"
            },
            {
                "type": "c",
                "description": "COMPRA NO ROTATIVO",
                "value": 51.97,
                "invoice_code": 0,
                "date": "28/01/2021"
            },
            {
                "type": "c",
                "description": "COMPRA NO ROTATIVO",
                "value": 203.01,
                "invoice_code": 0,
                "date": "28/01/2021"
            }
        ]
    },
    {
        "total": 314.88,
        "paid": 314.88,
        "minimum": 94.46,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "23793373029001268164019000106500800000000000000",
        "due_date": "28/01/2021",
        "invoice_code": 61955557,
        "transactions": [
            {
                "type": "c",
                "description": "FATURA ANTERIOR",
                "value": 134.89,
                "invoice_code": 61955557,
                "date": "28/12/2020"
            },
            {
                "type": "c",
                "description": "COMPRA",
                "value": 149.78,
                "invoice_code": 61955557,
                "date": "23/12/2020"
            },
            {
                "type": "d",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 134.89,
                "invoice_code": 61955557,
                "date": "23/12/2020"
            },
            {
                "type": "c",
                "description": "COMPRA",
                "value": 156.2,
                "invoice_code": 61955557,
                "date": "31/12/2020"
            },
            {
                "type": "c",
                "description": "ANUIDADE REDUZIDA (ECOFATURA)",
                "value": 8.9,
                "invoice_code": 61955557,
                "date": "13/01/2021"
            }
        ]
    },
    {
        "total": 134.89,
        "paid": 134.89,
        "minimum": 40.47,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "23793373029001268164019000106500800000000000192",
        "due_date": "28/12/2020",
        "invoice_code": 61033104,
        "transactions": [
            {
                "type": "c",
                "description": "FATURA ANTERIOR",
                "value": 307.45,
                "invoice_code": 61033104,
                "date": "28/11/2020"
            },
            {
                "type": "d",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 307.45,
                "invoice_code": 61033104,
                "date": "23/11/2020"
            },
            {
                "type": "c",
                "description": "COMPRA",
                "value": 125.99,
                "invoice_code": 61033104,
                "date": "30/11/2020"
            },
            {
                "type": "c",
                "description": "ANUIDADE REDUZIDA (ECOFATURA)",
                "value": 8.9,
                "invoice_code": 61033104,
                "date": "13/12/2020"
            }
        ]
    }
]
