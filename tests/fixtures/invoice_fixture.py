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
        "type": "d",
        "description": "FATURA ANTERIOR",
        "value": 82.55,
        "invoice_code": "58469061",
        "date": "16/09/2020",
    },
    {
        "type": "d",
        "description": "COMPRA NO PARCELADO (2/2)",
        "value": 70.48,
        "invoice_code": "58469061",
        "date": "20/08/2020"
    },
    {
        "type": "c",
        "description": "PAGAMENTOS EFETUADOS",
        "value": 82.55,
        "invoice_code": "58469061",
        "date": "02/09/2020"
    },
    {
        "type": "d",
        "description": "COMPRA",
        "value": 44.01,
        "invoice_code": "58469061",
        "date": "02/09/2020"
    },
    {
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
        "total": 82.55,
        "paid": 82.55,
        "minimum": 24.76,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "23792373044001219246064000852406100000000000000",
        "due_date": "16/09/2020",
        "closing_invoice_date": "01/09/2020",
        "invoice_code": "57670687",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7MTszNjQwNjU2OzU3NjcwNjg3OzgzMzIwO1M7MTM7TjswNS8wNC8yMDIxIDAwOjAwOjAw",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 71.11,
                "invoice_code": "57670687",
                "date": "16/08/2020"
            },
            {
                "type": "d",
                "description": "COMPRA NO PARCELADO (1/2)",
                "value": 70.48,
                "invoice_code": "57670687",
                "date": "20/08/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 71.11,
                "invoice_code": "57670687",
                "date": "20/08/2020"
            },
            {
                "type": "d",
                "description": "ANUIDADE REDUZIDA (ECOFATURA)",
                "value": 8.90,
                "invoice_code": "57670687",
                "date": "01/09/2020"
            },
            {
                "type": "d",
                "description": "ENCARGOS DE ROTATIVO",
                "value": 1.66,
                "invoice_code": "57670687",
                "date": "01/09/2020"
            },
            {
                "type": "d",
                "description": "JUROS DE MORA",
                "value": 0.09,
                "invoice_code": "57670687",
                "date": "01/09/2020"
            },
            {
                "type": "d",
                "description": "MULTA DE MORA",
                "value": 1.42,
                "invoice_code": "57670687",
                "date": "01/09/2020"
            }
        ]
    }
]

DMCARD_INVOICES_RESPONSE_REVOLVED = [
    {
        "lancamentos": [
            {
                "dataLancamento": "",
                "descricao": "SALDO FATURA ANTERIOR",
                "valor": 252.54,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "0"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "AMAZON.COM.BR         ",
                "valor": 75.23,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "0"
            },
            {
                "dataLancamento": "13/12/2020",
                "descricao": "IOF INTERNACIONAL",
                "valor": 123.26,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "0"
            },
            {
                "dataLancamento": "27/04/2021",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 252.54,
                "cartao": "",
                "tipoLancamento": "C",
                "codigoFatura": "0"
            },
            {
                "dataLancamento": "04/05/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 34.34,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "0"
            },
            {
                "dataLancamento": "08/05/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 35.78,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "0"
            },
            {
                "dataLancamento": "10/05/2021",
                "descricao": "A GALETERIA           ",
                "valor": 68.0,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "0"
            }
        ],
        "totalLancamentos": 7,
        "linhaDigitavel": "",
        "linkPagamento": None,
        "totalJaPago": 0.0,
        "totalPagar": 336.61,
        "minimoPagar": 0.0,
        "totalVencer": 0.0,
        "layoutTipo": -1,
        "cod_Fatura": 0,
        "vencimento": "2021-06-08T00:00:00",
        "fechado": "A",
        "mesano": None
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/04/2021",
                "descricao": "FATURA ANTERIOR",
                "valor": 2484.47,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "64877920"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "64877920"
            },
            {
                "dataLancamento": "25/03/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 44.3,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "64877920"
            },
            {
                "dataLancamento": "29/03/2021",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 133.01,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "64877920"
            },
            {
                "dataLancamento": "05/04/2021",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 2484.47,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "64877920"
            }
        ],
        "totalLancamentos": 5,
        "linhaDigitavel": "23793.37302 90013.056685 71000.106501 9 00000000000000",
        "linkPagamento": None,
        "totalJaPago": 252.54,
        "totalPagar": 252.54,
        "minimoPagar": 75.76,
        "totalVencer": 75.23,
        "layoutTipo": 2,
        "cod_Fatura": 64877920,
        "vencimento": "2021-05-08T00:00:00",
        "fechado": "S",
        "mesano": "042021"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/03/2021",
                "descricao": "FATURA ANTERIOR",
                "valor": 771.98,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "13/12/2020",
                "descricao": "AMZN Mktp US          ",
                "valor": 1931.95,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "25/02/2021",
                "descricao": "DS PARK ESTACIONAMENTO",
                "valor": 7.0,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "26/02/2021",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 771.98,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "02/03/2021",
                "descricao": "MERCURE COLINAS SJC   ",
                "valor": 38.0,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "04/03/2021",
                "descricao": "CENTRO AUT PORTAL JD S",
                "valor": 22.02,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "17/03/2021",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 101.84,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "21/03/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 38.11,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "22/03/2021",
                "descricao": "A GALETERIA           ",
                "valor": 49.0,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "22/03/2021",
                "descricao": "A GALETERIA           ",
                "valor": 28.0,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            },
            {
                "dataLancamento": "22/03/2021",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 193.32,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63949462"
            }
        ],
        "totalLancamentos": 12,
        "linhaDigitavel": "",
        "linkPagamento": None,
        "totalJaPago": 2484.47,
        "totalPagar": 2484.47,
        "minimoPagar": 745.34,
        "totalVencer": 150.46,
        "layoutTipo": 2,
        "cod_Fatura": 63949462,
        "vencimento": "2021-04-08T00:00:00",
        "fechado": "S",
        "mesano": "032021"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/02/2021",
                "descricao": "FATURA ANTERIOR",
                "valor": 1106.52,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "25/01/2021",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 1106.52,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "30/01/2021",
                "descricao": "PADARIA FUNCHALENSE   ",
                "valor": 31.82,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "30/01/2021",
                "descricao": "CARNES PANAMBY LTDA   ",
                "valor": 15.64,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "31/01/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 69.43,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "01/02/2021",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 185.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "04/02/2021",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 148.16,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "04/02/2021",
                "descricao": "CASA DE CARNES DAYTONA",
                "valor": 32.73,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "13/02/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 27.22,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "18/02/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 11.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "18/02/2021",
                "descricao": "CENTRO AUT PORTAL JD S",
                "valor": 128.19,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            },
            {
                "dataLancamento": "20/02/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 45.76,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "63015124"
            }
        ],
        "totalLancamentos": 13,
        "linhaDigitavel": "23793.37302 90012.822384 62000.106500 4 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzYzMDE1MTI0OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 771.98,
        "totalPagar": 771.98,
        "minimoPagar": 231.59,
        "totalVencer": 225.69,
        "layoutTipo": 2,
        "cod_Fatura": 63015124,
        "vencimento": "2021-03-08T00:00:00",
        "fechado": "S",
        "mesano": "022021"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/01/2021",
                "descricao": "FATURA ANTERIOR",
                "valor": 1673.19,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "29/12/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 1673.19,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "04/01/2021",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 133.69,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "13/01/2021",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 161.58,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "13/01/2021",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 17.29,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "14/01/2021",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 71.36,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "15/01/2021",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 180.74,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "20/01/2021",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 229.01,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            },
            {
                "dataLancamento": "22/01/2021",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 237.62,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "62091217"
            }
        ],
        "totalLancamentos": 10,
        "linhaDigitavel": "23793.37302 90012.703758 29000.106509 1 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzYyMDkxMjE3OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 1106.52,
        "totalPagar": 1106.52,
        "minimoPagar": 331.96,
        "totalVencer": 300.92,
        "layoutTipo": 2,
        "cod_Fatura": 62091217,
        "vencimento": "2021-02-08T00:00:00",
        "fechado": "S",
        "mesano": "012021"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/12/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 693.52,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "23/11/2020",
                "descricao": "AmazonPrimeBR         ",
                "valor": 9.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "27/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 59.94,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "27/11/2020",
                "descricao": "DOAÇÃO",
                "valor": 15.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "30/11/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 16.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "01/12/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 91.10,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "03/12/2020",
                "descricao": "CARNES PANAMBY LTDA   ",
                "valor": 116.70,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "04/12/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 229.12,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "11/12/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 14.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "13/12/2020",
                "descricao": "Amazon-Marketplace    ",
                "valor": 55.20,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "17/12/2020",
                "descricao": "DROGASIL 2540         ",
                "valor": 133.80,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "ENCARGOS DE ROTATIVO",
                "valor": 135.85,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "JUROS DE MORA",
                "valor": 7.17,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "MULTA DE MORA",
                "valor": 13.87,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            },
            {
                "dataLancamento": "24/12/2020",
                "descricao": "TARIFA DE ACIONAMENTO",
                "valor": 4.99,
                "cartao": "0000",
                "tipoLancamento": "D",
                "codigoFatura": "61166103"
            }
        ],
        "totalLancamentos": 16,
        "linhaDigitavel": "03399.25760 20100.000106 04493.001012 1 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzYxMTY2MTAzOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 1673.19,
        "totalPagar": 1673.19,
        "minimoPagar": 501.96,
        "totalVencer": 376.15,
        "layoutTipo": 2,
        "cod_Fatura": 61166103,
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
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "30/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 100.79,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "31/10/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 16.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "03/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 141.65,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "09/11/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 3459.97,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "11/11/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 14.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "16/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 140.64,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            },
            {
                "dataLancamento": "20/11/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 203.41,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "60281652"
            }
        ],
        "totalLancamentos": 9,
        "linhaDigitavel": "03399.25760 20100.000098 84981.501012 2 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzYwMjgxNjUyOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 0.00,
        "totalPagar": 693.52,
        "minimoPagar": 208.06,
        "totalVencer": 451.38,
        "layoutTipo": 2,
        "cod_Fatura": 60281652,
        "vencimento": "2020-12-08T00:00:00",
        "fechado": "S",
        "mesano": "112020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/10/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 1103.55,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "26/09/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 20.28,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "27/09/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 1499.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "27/09/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 597.40,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "29/09/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 56.56,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "30/09/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 1103.55,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "01/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 73.63,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "01/10/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 10.60,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "02/10/2020",
                "descricao": "ST MARCHE             ",
                "valor": 22.58,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "04/10/2020",
                "descricao": "DROGASIL 1152         ",
                "valor": 90.16,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "04/10/2020",
                "descricao": "DROG SAO PAULO FL 0982",
                "valor": 44.97,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "07/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 77.63,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "07/10/2020",
                "descricao": "MASSERIA FONTANINI    ",
                "valor": 40.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "09/10/2020",
                "descricao": "LOJA 5401             ",
                "valor": 13.43,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "11/10/2020",
                "descricao": "Amazon.com.br Digital ",
                "valor": 14.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "11/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 55.14,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "12/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 75.29,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "12/10/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 60.85,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "15/10/2020",
                "descricao": "MASSERIA FONTANINI    ",
                "valor": 66.50,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "18/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 88.77,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "20/10/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 89.28,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "23/10/2020",
                "descricao": "AmazonPrimeBR         ",
                "valor": 9.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            },
            {
                "dataLancamento": "23/10/2020",
                "descricao": "CASA DE CARNES DAYTONA",
                "valor": 377.87,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58872879"
            }
        ],
        "totalLancamentos": 24,
        "linhaDigitavel": "03399.25760 20100.000098 70446.901012 9 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzU4ODcyODc5OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 3459.97,
        "totalPagar": 3459.97,
        "minimoPagar": 1037.99,
        "totalVencer": 526.61,
        "layoutTipo": 2,
        "cod_Fatura": 58872879,
        "vencimento": "2020-11-08T00:00:00",
        "fechado": "S",
        "mesano": "102020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/09/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 849.35,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "29/08/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 184.35,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "31/08/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 849.35,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "02/09/2020",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 81.74,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "05/09/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 16.86,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "06/09/2020",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 270.41,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "11/09/2020",
                "descricao": "LOJA 5401             ",
                "valor": 0.01,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "11/09/2020",
                "descricao": "LOJA 5401             ",
                "valor": 11.98,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "12/09/2020",
                "descricao": "LOJA 5401             ",
                "valor": 6.95,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "12/09/2020",
                "descricao": "LOJA 5401             ",
                "valor": 6.95,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "12/09/2020",
                "descricao": "EST. LOJA 5401             ",
                "valor": 6.95,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "13/09/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 88.41,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "14/09/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 134.28,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "16/09/2020",
                "descricao": "LOJA 5401             ",
                "valor": 25.13,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "22/09/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 107.23,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            },
            {
                "dataLancamento": "24/09/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 100.97,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "58057012"
            }
        ],
        "totalLancamentos": 17,
        "linhaDigitavel": "03399.25760 20100.000098 60823.001015 1 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzU4MDU3MDEyOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 1103.55,
        "totalPagar": 1103.55,
        "minimoPagar": 331.06,
        "totalVencer": 601.84,
        "layoutTipo": 2,
        "cod_Fatura": 58057012,
        "vencimento": "2020-10-08T00:00:00",
        "fechado": "S",
        "mesano": "092020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/08/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 779.28,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "26/07/2020",
                "descricao": "COBASI GIOVANNI GRONCH",
                "valor": 66.40,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "27/07/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 779.28,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "29/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 73.68,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "29/07/2020",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 58.34,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "30/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 106.25,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "05/08/2020",
                "descricao": "ST MARCHE             ",
                "valor": 70.09,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "07/08/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 90.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "09/08/2020",
                "descricao": "Amazon.com.br         ",
                "valor": 75.22,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "12/08/2020",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 114.25,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "13/08/2020",
                "descricao": "DROG SAO PAULO FL 086 ",
                "valor": 112.37,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            },
            {
                "dataLancamento": "14/08/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 82.75,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "57274965"
            }
        ],
        "totalLancamentos": 12,
        "linhaDigitavel": "03399.25760 20100.000098 53568.301013 6 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzU3Mjc0OTY1OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 849.35,
        "totalPagar": 849.35,
        "minimoPagar": 254.81,
        "totalVencer": 677.07,
        "layoutTipo": 2,
        "cod_Fatura": 57274965,
        "vencimento": "2020-09-08T00:00:00",
        "fechado": "S",
        "mesano": "082020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/07/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 951.20,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "26/06/2020",
                "descricao": "PEG PESE SUPERMERCADOS",
                "valor": 162.88,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "29/06/2020",
                "descricao": "MAMBO PANAMBY         ",
                "valor": 64.28,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "30/06/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 951.20,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "08/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 98.46,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "11/07/2020",
                "descricao": "MAMBO PANAMBY         ",
                "valor": 18.88,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "11/07/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 38.76,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "12/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 124.56,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "15/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 60.87,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "20/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 133.69,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            },
            {
                "dataLancamento": "22/07/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 76.90,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "56524011"
            }
        ],
        "totalLancamentos": 11,
        "linhaDigitavel": "03399.25760 20100.000098 47104.901013 1 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzU2NTI0MDExOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 779.28,
        "totalPagar": 779.28,
        "minimoPagar": 233.78,
        "totalVencer": 0.0,
        "layoutTipo": 2,
        "cod_Fatura": 56524011,
        "vencimento": "2020-08-08T00:00:00",
        "fechado": "S",
        "mesano": "072020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/06/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 740.42,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "28/05/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 41.49,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "31/05/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 155.19,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "02/06/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 740.42,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "04/06/2020",
                "descricao": "MASSERIA FONTANINI    ",
                "valor": 40.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "10/06/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 184.33,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "15/06/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 120.73,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "17/06/2020",
                "descricao": "ST MARCHE             ",
                "valor": 169.67,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "20/06/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 41.39,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "22/06/2020",
                "descricao": "LOJA 5401             ",
                "valor": 53.74,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "22/06/2020",
                "descricao": "COBASI GIOVANNI GRONCH",
                "valor": 23.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            },
            {
                "dataLancamento": "24/06/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 121.66,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55795843"
            }
        ],
        "totalLancamentos": 12,
        "linhaDigitavel": "03399.25760 20100.000098 41279.401016 8 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzU1Nzk1ODQzOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 951.20,
        "totalPagar": 951.2,
        "minimoPagar": 285.36,
        "totalVencer": 0.0,
        "layoutTipo": 2,
        "cod_Fatura": 55795843,
        "vencimento": "2020-07-08T00:00:00",
        "fechado": "S",
        "mesano": "062020"
    },
    {
        "lancamentos": [
            {
                "dataLancamento": "08/05/2020",
                "descricao": "FATURA ANTERIOR",
                "valor": 392.37,
                "cartao": "",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "28/04/2020",
                "descricao": "ST MARCHE             ",
                "valor": 377.10,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "04/05/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 392.37,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "08/05/2020",
                "descricao": "PAG*CasualeAlimEireli ",
                "valor": 64.85,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "10/05/2020",
                "descricao": "CARNES PANAMBY LTDA   ",
                "valor": 109.68,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "12/05/2020",
                "descricao": "PAGAMENTOS EFETUADOS",
                "valor": 392.37,
                "cartao": "1268",
                "tipoLancamento": "C",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "17/05/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 11.70,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "17/05/2020",
                "descricao": "LOJA 5401             ",
                "valor": 26.60,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "18/05/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 195.00,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "20/05/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 58.78,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "24/05/2020",
                "descricao": "PAES E DOCES LE CHAMP ",
                "valor": 10.45,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "24/05/2020",
                "descricao": "DROG SAO PAULO FL 086 ",
                "valor": 33.22,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "24/05/2020",
                "descricao": "DROG SAO PAULO FL 086 ",
                "valor": 91.85,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            },
            {
                "dataLancamento": "24/05/2020",
                "descricao": "LJ 1722 PANAMBY       ",
                "valor": 153.56,
                "cartao": "1268",
                "tipoLancamento": "D",
                "codigoFatura": "55067992"
            }
        ],
        "totalLancamentos": 14,
        "linhaDigitavel": "03399.25760 20100.000098 07646.801014 4 00000000000000",
        "linkPagamento": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                         "=MTQ7RjszNzAyNzA0OzU1MDY3OTkyOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "totalJaPago": 740.42,
        "totalPagar": 740.42,
        "minimoPagar": 222.13,
        "totalVencer": 0.0,
        "layoutTipo": 2,
        "cod_Fatura": 55067992,
        "vencimento": "2020-06-08T00:00:00",
        "fechado": "S",
        "mesano": "052020"
    }
]

EXPECTED_RESULT = [
    {
        "total": 740.42,
        "paid": 740.42,
        "minimum": 222.13,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000009807646801014400000000000000",
        "due_date": "08/06/2020",
        "closing_invoice_date": "24/05/2020",
        "invoice_code": "55067992",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzU1MDY3OTkyOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 392.37,
                "invoice_code": "55067992",
                "date": "08/05/2020"
            },
            {
                "type": "d",
                "description": "ST MARCHE             ",
                "value": 377.1,
                "invoice_code": "55067992",
                "date": "28/04/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 392.37,
                "invoice_code": "55067992",
                "date": "04/05/2020"
            },
            {
                "type": "d",
                "description": "PAG*CasualeAlimEireli ",
                "value": 64.85,
                "invoice_code": "55067992",
                "date": "08/05/2020"
            },
            {
                "type": "d",
                "description": "CARNES PANAMBY LTDA   ",
                "value": 109.68,
                "invoice_code": "55067992",
                "date": "10/05/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 392.37,
                "invoice_code": "55067992",
                "date": "12/05/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 11.7,
                "invoice_code": "55067992",
                "date": "17/05/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 26.6,
                "invoice_code": "55067992",
                "date": "17/05/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 195.0,
                "invoice_code": "55067992",
                "date": "18/05/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 58.78,
                "invoice_code": "55067992",
                "date": "20/05/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 10.45,
                "invoice_code": "55067992",
                "date": "24/05/2020"
            },
            {
                "type": "d",
                "description": "DROG SAO PAULO FL 086 ",
                "value": 33.22,
                "invoice_code": "55067992",
                "date": "24/05/2020"
            },
            {
                "type": "d",
                "description": "DROG SAO PAULO FL 086 ",
                "value": 91.85,
                "invoice_code": "55067992",
                "date": "24/05/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 153.56,
                "invoice_code": "55067992",
                "date": "24/05/2020"
            }
        ]
    },
    {
        "total": 951.2,
        "paid": 951.2,
        "minimum": 285.36,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000009841279401016800000000000000",
        "due_date": "08/07/2020",
        "closing_invoice_date": "23/06/2020",
        "invoice_code": "55795843",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzU1Nzk1ODQzOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 740.42,
                "invoice_code": "55795843",
                "date": "08/06/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 41.49,
                "invoice_code": "55795843",
                "date": "28/05/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 155.19,
                "invoice_code": "55795843",
                "date": "31/05/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 740.42,
                "invoice_code": "55795843",
                "date": "02/06/2020"
            },
            {
                "type": "d",
                "description": "MASSERIA FONTANINI    ",
                "value": 40.0,
                "invoice_code": "55795843",
                "date": "04/06/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 184.33,
                "invoice_code": "55795843",
                "date": "10/06/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 120.73,
                "invoice_code": "55795843",
                "date": "15/06/2020"
            },
            {
                "type": "d",
                "description": "ST MARCHE             ",
                "value": 169.67,
                "invoice_code": "55795843",
                "date": "17/06/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 41.39,
                "invoice_code": "55795843",
                "date": "20/06/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 53.74,
                "invoice_code": "55795843",
                "date": "22/06/2020"
            },
            {
                "type": "d",
                "description": "COBASI GIOVANNI GRONCH",
                "value": 23.0,
                "invoice_code": "55795843",
                "date": "22/06/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 121.66,
                "invoice_code": "55795843",
                "date": "24/06/2020"
            }
        ]
    },
    {
        "total": 779.28,
        "paid": 779.28,
        "minimum": 233.78,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000009847104901013100000000000000",
        "due_date": "08/08/2020",
        "closing_invoice_date": "24/07/2020",
        "invoice_code": "56524011",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzU2NTI0MDExOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 951.2,
                "invoice_code": "56524011",
                "date": "08/07/2020"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 162.88,
                "invoice_code": "56524011",
                "date": "26/06/2020"
            },
            {
                "type": "d",
                "description": "MAMBO PANAMBY         ",
                "value": 64.28,
                "invoice_code": "56524011",
                "date": "29/06/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 951.2,
                "invoice_code": "56524011",
                "date": "30/06/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 98.46,
                "invoice_code": "56524011",
                "date": "08/07/2020"
            },
            {
                "type": "d",
                "description": "MAMBO PANAMBY         ",
                "value": 18.88,
                "invoice_code": "56524011",
                "date": "11/07/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 38.76,
                "invoice_code": "56524011",
                "date": "11/07/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 124.56,
                "invoice_code": "56524011",
                "date": "12/07/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 60.87,
                "invoice_code": "56524011",
                "date": "15/07/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 133.69,
                "invoice_code": "56524011",
                "date": "20/07/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 76.9,
                "invoice_code": "56524011",
                "date": "22/07/2020"
            }
        ]
    },
    {
        "total": 849.35,
        "paid": 849.35,
        "minimum": 254.81,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000009853568301013600000000000000",
        "due_date": "08/09/2020",
        "closing_invoice_date": "24/08/2020",
        "invoice_code": "57274965",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzU3Mjc0OTY1OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 779.28,
                "invoice_code": "57274965",
                "date": "08/08/2020"
            },
            {
                "type": "d",
                "description": "COBASI GIOVANNI GRONCH",
                "value": 66.4,
                "invoice_code": "57274965",
                "date": "26/07/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 779.28,
                "invoice_code": "57274965",
                "date": "27/07/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 73.68,
                "invoice_code": "57274965",
                "date": "29/07/2020"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 58.34,
                "invoice_code": "57274965",
                "date": "29/07/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 106.25,
                "invoice_code": "57274965",
                "date": "30/07/2020"
            },
            {
                "type": "d",
                "description": "ST MARCHE             ",
                "value": 70.09,
                "invoice_code": "57274965",
                "date": "05/08/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 90.0,
                "invoice_code": "57274965",
                "date": "07/08/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.22,
                "invoice_code": "57274965",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 114.25,
                "invoice_code": "57274965",
                "date": "12/08/2020"
            },
            {
                "type": "d",
                "description": "DROG SAO PAULO FL 086 ",
                "value": 112.37,
                "invoice_code": "57274965",
                "date": "13/08/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 82.75,
                "invoice_code": "57274965",
                "date": "14/08/2020"
            }
        ]
    },
    {
        "total": 1103.55,
        "paid": 1103.55,
        "minimum": 331.06,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000009860823001015100000000000000",
        "due_date": "08/10/2020",
        "closing_invoice_date": "23/09/2020",
        "invoice_code": "58057012",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzU4MDU3MDEyOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 849.35,
                "invoice_code": "58057012",
                "date": "08/09/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "58057012",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 184.35,
                "invoice_code": "58057012",
                "date": "29/08/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 849.35,
                "invoice_code": "58057012",
                "date": "31/08/2020"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 81.74,
                "invoice_code": "58057012",
                "date": "02/09/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 16.86,
                "invoice_code": "58057012",
                "date": "05/09/2020"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 270.41,
                "invoice_code": "58057012",
                "date": "06/09/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 0.01,
                "invoice_code": "58057012",
                "date": "11/09/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 11.98,
                "invoice_code": "58057012",
                "date": "11/09/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 6.95,
                "invoice_code": "58057012",
                "date": "12/09/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 6.95,
                "invoice_code": "58057012",
                "date": "12/09/2020"
            },
            {
                "type": "c",
                "description": "EST. LOJA 5401             ",
                "value": 6.95,
                "invoice_code": "58057012",
                "date": "12/09/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 88.41,
                "invoice_code": "58057012",
                "date": "13/09/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 134.28,
                "invoice_code": "58057012",
                "date": "14/09/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 25.13,
                "invoice_code": "58057012",
                "date": "16/09/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 107.23,
                "invoice_code": "58057012",
                "date": "22/09/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 100.97,
                "invoice_code": "58057012",
                "date": "24/09/2020"
            }
        ]
    },
    {
        "total": 3459.97,
        "paid": 3459.97,
        "minimum": 1037.99,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000009870446901012900000000000000",
        "due_date": "08/11/2020",
        "closing_invoice_date": "24/10/2020",
        "invoice_code": "58872879",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzU4ODcyODc5OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 1103.55,
                "invoice_code": "58872879",
                "date": "08/10/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "58872879",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 20.28,
                "invoice_code": "58872879",
                "date": "26/09/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 1499.0,
                "invoice_code": "58872879",
                "date": "27/09/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 597.4,
                "invoice_code": "58872879",
                "date": "27/09/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 56.56,
                "invoice_code": "58872879",
                "date": "29/09/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 1103.55,
                "invoice_code": "58872879",
                "date": "30/09/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 73.63,
                "invoice_code": "58872879",
                "date": "01/10/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 10.6,
                "invoice_code": "58872879",
                "date": "01/10/2020"
            },
            {
                "type": "d",
                "description": "ST MARCHE             ",
                "value": 22.58,
                "invoice_code": "58872879",
                "date": "02/10/2020"
            },
            {
                "type": "d",
                "description": "DROGASIL 1152         ",
                "value": 90.16,
                "invoice_code": "58872879",
                "date": "04/10/2020"
            },
            {
                "type": "d",
                "description": "DROG SAO PAULO FL 0982",
                "value": 44.97,
                "invoice_code": "58872879",
                "date": "04/10/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 77.63,
                "invoice_code": "58872879",
                "date": "07/10/2020"
            },
            {
                "type": "d",
                "description": "MASSERIA FONTANINI    ",
                "value": 40.0,
                "invoice_code": "58872879",
                "date": "07/10/2020"
            },
            {
                "type": "d",
                "description": "LOJA 5401             ",
                "value": 13.43,
                "invoice_code": "58872879",
                "date": "09/10/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br Digital ",
                "value": 14.9,
                "invoice_code": "58872879",
                "date": "11/10/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 55.14,
                "invoice_code": "58872879",
                "date": "11/10/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 75.29,
                "invoice_code": "58872879",
                "date": "12/10/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 60.85,
                "invoice_code": "58872879",
                "date": "12/10/2020"
            },
            {
                "type": "d",
                "description": "MASSERIA FONTANINI    ",
                "value": 66.5,
                "invoice_code": "58872879",
                "date": "15/10/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 88.77,
                "invoice_code": "58872879",
                "date": "18/10/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 89.28,
                "invoice_code": "58872879",
                "date": "20/10/2020"
            },
            {
                "type": "d",
                "description": "AmazonPrimeBR         ",
                "value": 9.9,
                "invoice_code": "58872879",
                "date": "23/10/2020"
            },
            {
                "type": "d",
                "description": "CASA DE CARNES DAYTONA",
                "value": 377.87,
                "invoice_code": "58872879",
                "date": "23/10/2020"
            }
        ]
    },
    {
        "total": 693.52,
        "paid": 0.0,
        "minimum": 208.06,
        "amount_due": 693.52,
        "status": "revolved",
        "digitable": "03399257602010000009884981501012200000000000000",
        "due_date": "08/12/2020",
        "closing_invoice_date": "23/11/2020",
        "invoice_code": "60281652",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzYwMjgxNjUyOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 3459.97,
                "invoice_code": "60281652",
                "date": "08/11/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "60281652",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 100.79,
                "invoice_code": "60281652",
                "date": "30/10/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br Digital ",
                "value": 16.9,
                "invoice_code": "60281652",
                "date": "31/10/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 141.65,
                "invoice_code": "60281652",
                "date": "03/11/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 3459.97,
                "invoice_code": "60281652",
                "date": "09/11/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br Digital ",
                "value": 14.9,
                "invoice_code": "60281652",
                "date": "11/11/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 140.64,
                "invoice_code": "60281652",
                "date": "16/11/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 203.41,
                "invoice_code": "60281652",
                "date": "20/11/2020"
            }
        ]
    },
    {
        "total": 1673.19,
        "paid": 1673.19,
        "minimum": 501.96,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "03399257602010000010604493001012100000000000000",
        "due_date": "08/01/2021",
        "closing_invoice_date": "24/12/2020",
        "invoice_code": "61166103",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzYxMTY2MTAzOzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 693.52,
                "invoice_code": "61166103",
                "date": "08/12/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "61166103",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "AmazonPrimeBR         ",
                "value": 9.9,
                "invoice_code": "61166103",
                "date": "23/11/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 59.94,
                "invoice_code": "61166103",
                "date": "27/11/2020"
            },
            {
                "type": "d",
                "description": "DOAÇÃO",
                "value": 15.0,
                "invoice_code": "61166103",
                "date": "27/11/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br Digital ",
                "value": 16.9,
                "invoice_code": "61166103",
                "date": "30/11/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 91.1,
                "invoice_code": "61166103",
                "date": "01/12/2020"
            },
            {
                "type": "d",
                "description": "CARNES PANAMBY LTDA   ",
                "value": 116.7,
                "invoice_code": "61166103",
                "date": "03/12/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 229.12,
                "invoice_code": "61166103",
                "date": "04/12/2020"
            },
            {
                "type": "d",
                "description": "Amazon.com.br Digital ",
                "value": 14.9,
                "invoice_code": "61166103",
                "date": "11/12/2020"
            },
            {
                "type": "d",
                "description": "Amazon-Marketplace    ",
                "value": 55.2,
                "invoice_code": "61166103",
                "date": "13/12/2020"
            },
            {
                "type": "d",
                "description": "DROGASIL 2540         ",
                "value": 133.8,
                "invoice_code": "61166103",
                "date": "17/12/2020"
            },
            {
                "type": "d",
                "description": "ENCARGOS DE ROTATIVO",
                "value": 135.85,
                "invoice_code": "61166103",
                "date": "24/12/2020"
            },
            {
                "type": "d",
                "description": "JUROS DE MORA",
                "value": 7.17,
                "invoice_code": "61166103",
                "date": "24/12/2020"
            },
            {
                "type": "d",
                "description": "MULTA DE MORA",
                "value": 13.87,
                "invoice_code": "61166103",
                "date": "24/12/2020"
            },
            {
                "type": "d",
                "description": "TARIFA DE ACIONAMENTO",
                "value": 4.99,
                "invoice_code": "61166103",
                "date": "24/12/2020"
            }
        ]
    },
    {
        "total": 1106.52,
        "paid": 1106.52,
        "minimum": 331.96,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "23793373029001270375829000106509100000000000000",
        "due_date": "08/02/2021",
        "closing_invoice_date": "24/01/2021",
        "invoice_code": "62091217",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzYyMDkxMjE3OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 1673.19,
                "invoice_code": "62091217",
                "date": "08/01/2021"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "62091217",
                "date": "09/08/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 1673.19,
                "invoice_code": "62091217",
                "date": "29/12/2020"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 133.69,
                "invoice_code": "62091217",
                "date": "04/01/2021"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 161.58,
                "invoice_code": "62091217",
                "date": "13/01/2021"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 17.29,
                "invoice_code": "62091217",
                "date": "13/01/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 71.36,
                "invoice_code": "62091217",
                "date": "14/01/2021"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 180.74,
                "invoice_code": "62091217",
                "date": "15/01/2021"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 229.01,
                "invoice_code": "62091217",
                "date": "20/01/2021"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 237.62,
                "invoice_code": "62091217",
                "date": "22/01/2021"
            }
        ]
    },
    {
        "total": 771.98,
        "paid": 771.98,
        "minimum": 231.59,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "23793373029001282238462000106500400000000000000",
        "due_date": "08/03/2021",
        "closing_invoice_date": "21/02/2021",
        "invoice_code": "63015124",
        "pdf_url": "https://www.dmcardweb.com.br/siscred/Faturas/FaturaEmPDF.ashx?p"
                   "=MTQ7RjszNzAyNzA0OzYzMDE1MTI0OzEwMzA0MDtTOzEzO047MTMvMDUvMjAyMSAwMDowMDowMA==",
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 1106.52,
                "invoice_code": "63015124",
                "date": "08/02/2021"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "63015124",
                "date": "09/08/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 1106.52,
                "invoice_code": "63015124",
                "date": "25/01/2021"
            },
            {
                "type": "d",
                "description": "PADARIA FUNCHALENSE   ",
                "value": 31.82,
                "invoice_code": "63015124",
                "date": "30/01/2021"
            },
            {
                "type": "d",
                "description": "CARNES PANAMBY LTDA   ",
                "value": 15.64,
                "invoice_code": "63015124",
                "date": "30/01/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 69.43,
                "invoice_code": "63015124",
                "date": "31/01/2021"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 185.9,
                "invoice_code": "63015124",
                "date": "01/02/2021"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 148.16,
                "invoice_code": "63015124",
                "date": "04/02/2021"
            },
            {
                "type": "d",
                "description": "CASA DE CARNES DAYTONA",
                "value": 32.73,
                "invoice_code": "63015124",
                "date": "04/02/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 27.22,
                "invoice_code": "63015124",
                "date": "13/02/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 11.9,
                "invoice_code": "63015124",
                "date": "18/02/2021"
            },
            {
                "type": "d",
                "description": "CENTRO AUT PORTAL JD S",
                "value": 128.19,
                "invoice_code": "63015124",
                "date": "18/02/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 45.76,
                "invoice_code": "63015124",
                "date": "20/02/2021"
            }
        ]
    },
    {
        "total": 2484.47,
        "paid": 2484.47,
        "minimum": 745.34,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "",
        "due_date": "08/04/2021",
        "closing_invoice_date": "24/03/2021",
        "invoice_code": "63949462",
        "pdf_url": None,
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 771.98,
                "invoice_code": "63949462",
                "date": "08/03/2021"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "63949462",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "AMZN Mktp US          ",
                "value": 1931.95,
                "invoice_code": "63949462",
                "date": "13/12/2020"
            },
            {
                "type": "d",
                "description": "DS PARK ESTACIONAMENTO",
                "value": 7.0,
                "invoice_code": "63949462",
                "date": "25/02/2021"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 771.98,
                "invoice_code": "63949462",
                "date": "26/02/2021"
            },
            {
                "type": "d",
                "description": "MERCURE COLINAS SJC   ",
                "value": 38.0,
                "invoice_code": "63949462",
                "date": "02/03/2021"
            },
            {
                "type": "d",
                "description": "CENTRO AUT PORTAL JD S",
                "value": 22.02,
                "invoice_code": "63949462",
                "date": "04/03/2021"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 101.84,
                "invoice_code": "63949462",
                "date": "17/03/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 38.11,
                "invoice_code": "63949462",
                "date": "21/03/2021"
            },
            {
                "type": "d",
                "description": "A GALETERIA           ",
                "value": 49.0,
                "invoice_code": "63949462",
                "date": "22/03/2021"
            },
            {
                "type": "d",
                "description": "A GALETERIA           ",
                "value": 28.0,
                "invoice_code": "63949462",
                "date": "22/03/2021"
            },
            {
                "type": "d",
                "description": "PEG PESE SUPERMERCADOS",
                "value": 193.32,
                "invoice_code": "63949462",
                "date": "22/03/2021"
            }
        ]
    },
    {
        "total": 252.54,
        "paid": 252.54,
        "minimum": 75.76,
        "amount_due": 0.0,
        "status": "paid",
        "digitable": "23793373029001305668571000106501900000000000000",
        "due_date": "08/05/2021",
        "closing_invoice_date": "23/04/2021",
        "invoice_code": "64877920",
        "pdf_url": None,
        "transactions": [
            {
                "type": "d",
                "description": "FATURA ANTERIOR",
                "value": 2484.47,
                "invoice_code": "64877920",
                "date": "08/04/2021"
            },
            {
                "type": "d",
                "description": "Amazon.com.br         ",
                "value": 75.23,
                "invoice_code": "64877920",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 44.3,
                "invoice_code": "64877920",
                "date": "25/03/2021"
            },
            {
                "type": "d",
                "description": "LJ 1722 PANAMBY       ",
                "value": 133.01,
                "invoice_code": "64877920",
                "date": "29/03/2021"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 2484.47,
                "invoice_code": "64877920",
                "date": "05/04/2021"
            }
        ]
    },
    {
        "total": 336.61,
        "paid": 0.0,
        "minimum": 0.0,
        "amount_due": 336.61,
        "status": "open",
        "digitable": "",
        "due_date": "08/06/2021",
        "closing_invoice_date": "24/05/2021",
        "invoice_code": "0",
        "pdf_url": None,
        "transactions": [
            {
                "type": "d",
                "description": "SALDO FATURA ANTERIOR",
                "value": 252.54,
                "invoice_code": "0",
                "date": ""
            },
            {
                "type": "d",
                "description": "AMAZON.COM.BR         ",
                "value": 75.23,
                "invoice_code": "0",
                "date": "09/08/2020"
            },
            {
                "type": "d",
                "description": "IOF INTERNACIONAL",
                "value": 123.26,
                "invoice_code": "0",
                "date": "13/12/2020"
            },
            {
                "type": "c",
                "description": "PAGAMENTOS EFETUADOS",
                "value": 252.54,
                "invoice_code": "0",
                "date": "27/04/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 34.34,
                "invoice_code": "0",
                "date": "04/05/2021"
            },
            {
                "type": "d",
                "description": "PAES E DOCES LE CHAMP ",
                "value": 35.78,
                "invoice_code": "0",
                "date": "08/05/2021"
            },
            {
                "type": "d",
                "description": "A GALETERIA           ",
                "value": 68.0,
                "invoice_code": "0",
                "date": "10/05/2021"
            }
        ]
    }
]
