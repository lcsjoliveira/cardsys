import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional

LOGGER = logging.getLogger("sLogger")
DAY = slice(8, 10)
MONTH = slice(5, 7)
YEAR = slice(0, 4)
OVERDUE = 'overdue'
REVOLVED = 'revolved'
CLOSED_STATUS_SET = {OVERDUE, 'paid', 'closed'}
PROXY_API_STATUS_CLOSED = 'S'
PROXY_API_STATUS_OPEN = 'A'


class DMCardInvoicesParser:

    def invoices_parser(self, invoices: List[Dict]) -> List[Dict]:
        LOGGER.debug('Getting invoices parser')
        invoices = [self.invoice_parser(invoice) for invoice in invoices if invoice]
        invoices.reverse()

        all_status = [
            PROXY_API_STATUS_CLOSED if invoice.get('status') in CLOSED_STATUS_SET else PROXY_API_STATUS_OPEN
            for invoice in invoices
        ]
        for index, invoice in enumerate(invoices[: -1]):
            if invoice.get('status') == OVERDUE and PROXY_API_STATUS_CLOSED in all_status[index + 1:]:
                invoice['status'] = REVOLVED

        return invoices

    def invoice_parser(self, invoice: dict) -> dict:
        return {
            'total': float(invoice.get('totalPagar')),
            'paid': float(invoice.get('totalJaPago')),
            'minimum': float(invoice.get('minimoPagar')),
            'amount_due': float(invoice.get('totalPagar')) - float(invoice.get('totalJaPago')),
            'status': self.get_status(
                status=invoice.get('fechado'),
                paid=float(invoice.get('totalJaPago')),
                minimum=float(invoice.get('minimoPagar')),
                due_date=self.format_date(invoice.get('vencimento'))
            ),
            'digitable': self.sanitize_digitable(digitable=invoice.get('linhaDigitavel')),
            'due_date': self.format_date(invoice.get('vencimento')),
            'closing_invoice_date': self.get_closing_invoice_date(
                due_date=self.format_date(invoice.get('vencimento')),
                days=15
            ),
            'invoice_code': str(invoice.get('cod_Fatura')),
            'pdf_url': invoice.get('linkPagamento'),
            'transactions': self.transactions_parser(transactions=invoice.get('lancamentos'))
        }

    def transactions_parser(self, transactions: List[Dict]) -> List[Dict]:
        LOGGER.debug('Getting transactions parser')
        return [self.__transaction_parser(transaction) for transaction in transactions]

    def __transaction_parser(self, transaction: dict) -> dict:
        return {
            'type': transaction.get('tipoLancamento').lower(),
            'description': transaction.get('descricao'),
            'value': float(transaction.get('valor')),
            'invoice_code': transaction.get('codigoFatura'),
            'date': transaction.get('dataLancamento')
        }

    def format_date(self, date: str) -> Optional[str]:
        if not date:
            return
        return f'{date[DAY]}/{date[MONTH]}/{date[YEAR]}'

    def sanitize_digitable(self, digitable):
        try:
            return ''.join(i for i in digitable if i.isdigit())
        except TypeError:
            return ''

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

    def get_closing_invoice_date(self, due_date: str, days: int) -> str:
        due_date = datetime.strptime(due_date, '%d/%m/%Y')
        closing_invoice_date = due_date.date() - timedelta(days=days)
        return closing_invoice_date.strftime('%d/%m/%Y')
