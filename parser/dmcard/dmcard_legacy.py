import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional

LOGGER = logging.getLogger("sLogger")
DAY = slice(8, 10)
MONTH = slice(5, 7)
YEAR = slice(0, 4)


class DMCardLegacyParser:

    def pdf_link_parser(self, invoices: List[Dict], associated_code: str, dm_card_legacy_connection) -> List[Dict]:
        LOGGER.debug('PDF link parser')
        for invoice in invoices:
            if invoice.get('status') == 'closed' or invoice.get('status') == 'overdue':
                pdf_url = dm_card_legacy_connection.get_pdf_link(
                    associated_code=associated_code,
                    invoice_code=invoice.get('invoice_code')
                )
                invoice['pdf_url'] = pdf_url
        return invoices

    def invoices_parser(self, invoices: List[Dict]) -> List[Dict]:
        LOGGER.debug('Getting invoices legacy parser')
        return [self.invoice_parser(invoice) for invoice in invoices]

    def invoice_parser(self, invoice: dict) -> dict:
        return {
            'total': float(invoice.get('TotalPagar')),
            'paid': float(invoice.get('TotalJaPago')),
            'minimum': float(invoice.get('MinimoPagar')),
            'amount_due': float(invoice.get('TotalVencer')),
            'status': self.get_status(
                status=invoice.get('Fechado'),
                paid=float(invoice.get('TotalJaPago')),
                minimum=float(invoice.get('MinimoPagar')),
                due_date=self.format_date(invoice.get('Vencimento'))
            ),
            'digitable': self.sanitize_digitable(digitable=invoice.get('LinhaDigitavel')),
            'due_date': self.format_date(invoice.get('Vencimento')),
            'invoice_code': invoice.get('Cod_Fatura'),
            'pdf_url': '',
            'transactions': self.transactions_parser(transactions=invoice.get('MovimentosFatura'))
        }

    def transactions_parser(self, transactions: List[Dict]) -> List[Dict]:
        LOGGER.debug('Getting transactions legacy parser')
        return [self.__transaction_parser(transaction) for transaction in transactions]

    def __transaction_parser(self, transaction: dict) -> dict:
        return {
            'type': self.sign_to_type(sign=transaction.get('Sinal')),
            'description': transaction.get('Lancamento'),
            'value': float(transaction.get('Valor')),
            'invoice_code': transaction.get('CodFatura'),
            'date': self.format_date(date=transaction.get('Data'))
        }

    def format_date(self, date: str) -> Optional[str]:
        if not date:
            return
        return f'{date[DAY]}/{date[MONTH]}/{date[YEAR]}'

    def sign_to_type(self, sign: str) -> str:
        result = ''
        if sign == '-':
            result = 'd'
        elif sign == '+':
            result = 'c'
        return result

    def sanitize_digitable(self, digitable):
        return ''.join(i for i in digitable if i.isdigit())

    def get_status(self, status: str, paid: float, minimum: float, due_date: str) -> str:
        result = ''
        if status == 'A':
            result = 'open'
        elif status == 'S' and \
                paid < minimum and \
                datetime.strptime(due_date, '%d/%m/%Y').date() < (datetime.now().date() - timedelta(days=69)):
            result = 'overdue'
        elif status == 'S' and paid >= minimum:
            result = 'paid'
        elif status == 'S' and paid < minimum:
            result = 'closed'
        return result
