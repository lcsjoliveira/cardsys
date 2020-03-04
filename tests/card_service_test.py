import pytest
from unittest.mock import patch

from services.api.card_service import CardService

@pytest.fixture
def mock_http_call():
    return [{'cartao': '6048 **** **** 4998', 
        'melhorDiaCompra': 18, 
        'limiteTotal': '500,00', 
        'limiteUtilizado': '0,00', 
        'codigoEmpresa': 1, 
        'nomeEmpresa': 'UNIDADE TESTE', 
        'statusCartao': 'B'}, 
        {'cartao': '6048 **** **** 4765', 
        'melhorDiaCompra': 18, 
        'limiteTotal': '500,00', 
        'limiteUtilizado': '0,00', 
        'codigoEmpresa': 1, 
        'nomeEmpresa': 'UNIDADE TESTE', 
        'statusCartao': 'L'}]

@patch.object(CardService, 'complexity_general_request')
def test_should_return_a_list_of_cards(request_mock, mock_http_call):
    request_mock.return_value = mock_http_call

    tax_id = '42623529515'
    card_interface = CardService()

    customer_cards = card_interface.get_customer_cards_by_tax_id(tax_id)
    
    assert customer_cards[0]["cartao"] == "6048 **** **** 4998", "get customer cards isn't working properly"
    assert customer_cards[1]["cartao"] == "6048 **** **** 4765", "get customer cards isn't working properly"
