import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional

LOGGER = logging.getLogger("sLogger")
DAY = slice(8, 10)
MONTH = slice(5, 7)
YEAR = slice(0, 4)


class DMCardLegacyParser:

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
            'closing_invoice_date': self.get_closing_invoice_date(
                due_date=self.format_date(invoice.get('Vencimento')),
                days=15
            ),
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

    def data_pdf_link_parser(self, associated_code: str, invoice_code: int) -> dict:
        return {
            'codAssociado': associated_code,
            'tipo': 1,
            'CodOperadora': 14,
            'CodFatura': invoice_code
        }

    def get_closing_invoice_date(self, due_date: str, days: int) -> str:
        due_date = datetime.strptime(due_date, '%d/%m/%Y')
        closing_invoice_date = due_date.date() - timedelta(days=days)
        return closing_invoice_date.strftime('%d/%m/%Y')
