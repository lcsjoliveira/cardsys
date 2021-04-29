import unittest
from datetime import datetime

import pytest
from utilslib.connections.base_request import Requests
from utilslib.exceptions.server import RequestError

from exceptions.dmcard import IncreasePeriodNotAllowed
from services.card_service import CardService


class TestIncreaseLimitService(unittest.TestCase):
    mocker = None

    @pytest.fixture(autouse=True)
    def __inject_fixtures(self, mocker):
        """ Injection of mock """
        self.mocker = mocker

    def test_increase_limit_successfully(self):
        self.mocker.patch.object(
            Requests,
            'put',
            return_value={
                'ResultCode': 1,
                'ResultStatus': True,
                'ResultDescription': 'Parabéns! O aumento de limite do seu cartão foi aprovado e você recebeu um '
                                     'acréscimo de R$200,00 para realizar suas compras. \nAproveite!'
            }
        )
        datetime_str = '23/04/2021 22:31:00'
        result = CardService().increase_limit(
            card_id='8036014_9984008',
            tax_id='86847816007',
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result == {'value': 200.0}

    def test_increase_limit_failure_request_error(self):
        self.mocker.patch.object(
            Requests,
            'put',
            side_effect=RequestError(
                code='404',
                body=''
            )
        )
        datetime_str = '23/04/2021 06:00:00'
        with self.assertRaises(RequestError):
            CardService().increase_limit(
                card_id='8036014_9984008',
                tax_id='86847816007',
                check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
            )

    def test_increase_limit_failure_data_error(self):
        self.mocker.patch.object(
            Requests,
            'put',
            return_value={
                'ResultCode': 3,
                'ResultStatus': False,
                'ResultDescription': 'Neste momento não conseguimos aumentar seu limite além do que já está '
                                     'disponível hoje. Você já atingiu o limite máximo disponível para o cartão '
                                     'DMCARD MASTERCARD, parabéns! ;)'
            }
        )
        datetime_str = '23/04/2021 23:00:00'
        with self.assertRaises(RequestError):
            CardService().increase_limit(
                card_id='8036014_9984008',
                tax_id='86847816007',
                check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
            )

    def test_increase_limit_failure_period_not_allowed(self):
        self.mocker.patch.object(
            Requests,
            'put',
            return_value={
                'ResultCode': 1,
                'ResultStatus': True,
                'ResultDescription': 'Parabéns! O aumento de limite do seu cartão foi aprovado e você recebeu um '
                                     'acréscimo de R$200,00 para realizar suas compras. \nAproveite!'
            }
        )
        datetime_str = '23/04/2021 23:00:01'
        with self.assertRaises(IncreasePeriodNotAllowed):
            CardService().increase_limit(
                card_id='8036014_9984008',
                tax_id='86847816007',
                check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
            )

    def test_is_enable_to_increase_limit_6_00(self):
        datetime_str = '23/04/2021 06:00:00'
        result = CardService().is_enable_to_increase_limit(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is True

    def test_is_enable_to_increase_limit_5_59_59(self):
        datetime_str = '23/04/2021 05:59:59'
        result = CardService().is_enable_to_increase_limit(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is False

    def test_is_enable_to_increase_limit_23_00_01(self):
        datetime_str = '23/04/2021 23:00:01'
        result = CardService().is_enable_to_increase_limit(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is False

    def test_is_enable_to_increase_limit_23_00(self):
        datetime_str = '23/04/2021 23:00:00'
        result = CardService().is_enable_to_increase_limit(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is True

    def test_is_enable_to_increase_limit_15_00(self):
        datetime_str = '23/04/2021 15:00:00'
        result = CardService().is_enable_to_increase_limit(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is True

    def test_is_enable_to_increase_limit_03_00(self):
        datetime_str = '23/04/2021 03:00:00'
        result = CardService().is_enable_to_increase_limit(
            check_time=datetime.strptime(datetime_str, '%d/%m/%Y %H:%M:%S').time()
        )
        assert result is False
