import logging

from datetime import datetime, timedelta
from dateutil.rrule import rrule, MONTHLY
from dateutil.relativedelta import relativedelta
from typing import List, Dict, Optional

LOGGER = logging.getLogger("sLogger")

OVERDUE = 'overdue'
REVOLVED = 'revolved'
PROXY_API_STATUS_CLOSED = 'S'


class DMCardInvoicesParser:

    @staticmethod
    def find_invoice_parsed(date: str, invoices_parsed: list) -> list:
        return list(
            filter(lambda invoice_parsed: date in invoice_parsed.get('due_date'), invoices_parsed)
        )

    @staticmethod
    def get_fake_invoice(date: str) -> dict:
        return {
            "total": 0.0,
            "paid": 0.0,
            "minimum": 0.0,
            "amount_due": 0.0,
            "status": "closed",
            "digitable": "",
            "due_date": datetime.strptime(date, '%m/%Y').strftime('%d/%m/%Y'),
            "closing_invoice_date": "",
            "invoice_code": "-1",
            "pdf_url": None,
            "transactions": []
        }

    def invoices_parser(self, invoices: List[Dict], card: dict) -> List[Dict]:
        LOGGER.debug('Parsing invoices from Proxy API response')
        invoices_parsed = []
        has_closed_invoice = False

        for invoice in invoices:
            if not invoice:
                continue

            if invoice.get('fechado') == PROXY_API_STATUS_CLOSED:
                has_closed_invoice = True

            invoice_parsed = self.__invoice_parser(invoice=invoice, card_number=card.get('card'))
            if invoice_parsed.get('status') == OVERDUE and has_closed_invoice:
                invoice_parsed['status'] = REVOLVED

            invoices_parsed.append(invoice_parsed)

        result = []

        if invoices_parsed:
            end = datetime.strptime(invoices_parsed[0].get('due_date'), '%d/%m/%Y')
            start = end - relativedelta(months=12)
            invoice_dates = [date.strftime("%m/%Y") for date in rrule(MONTHLY, dtstart=start.date(), until=end.date())]

            for invoice_date in invoice_dates:
                invoice_found = self.find_invoice_parsed(invoice_date, invoices_parsed)
                if not invoice_found:
                    result.append(self.get_fake_invoice(invoice_date))
                else:
                    result.extend(invoice_found)

        return result[::-1]

    def __invoice_parser(self, invoice: dict, card_number: str) -> dict:
        return {
            'total': float(invoice.get('totalPagar')),
            'paid': float(invoice.get('totalJaPago')),
            'minimum': float(invoice.get('minimoPagar')),
            'amount_due': float(invoice.get('totalPagar')) - float(invoice.get('totalJaPago')),
            'status': self.get_status(
                status=invoice.get('fechado'),
                paid=float(invoice.get('totalJaPago')),
                minimum=float(invoice.get('minimoPagar')),
                due_date=self.format_due_date(invoice.get('vencimento'))
            ),
            'digitable': self.sanitize_digitable(digitable=invoice.get('linhaDigitavel')),
            'due_date': self.format_due_date(invoice.get('vencimento')),
            'closing_invoice_date': self.get_closing_invoice_date(
                due_date=self.format_due_date(invoice.get('vencimento')),
                days=15
            ),
            'invoice_code': str(invoice.get('cod_Fatura')),
            'pdf_url': invoice.get('linkPagamento'),
            'transactions': self.transactions_parser(transactions=invoice.get('lancamentos'), card_number=card_number)
        }

    def transactions_parser(self, transactions: List[Dict], card_number: str) -> List[Dict]:
        return [
            self.__transaction_parser(transaction=transaction, card_number=card_number) for transaction in transactions
        ]

    def __transaction_parser(self, transaction: dict, card_number: str) -> dict:
        return {
            'card': card_number,
            'type': transaction.get('tipoLancamento').lower(),
            'description': transaction.get('descricao'),
            'value': float(transaction.get('valor')),
            'invoice_code': transaction.get('codigoFatura'),
            'date': transaction.get('dataLancamento')
        }

    def format_due_date(self, date: str) -> Optional[str]:
        try:
            return datetime.strptime(date, '%Y-%m-%dT%H:%M:%S').strftime('%d/%m/%Y')
        except Exception:
            LOGGER.error(f'Unexpected date value while parsing due date: {date}')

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
