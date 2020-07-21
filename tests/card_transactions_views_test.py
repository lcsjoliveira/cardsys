from actions.card_action import CardAction
from datetime import datetime
from dateutil.relativedelta import relativedelta


def test_invalid_view_name_should_return_none():
    """
    Test invalid views name to return none value
    """
    assert CardAction._return_view(None) is None # pylint: disable=protected-access
    assert CardAction._return_view('papibaquigrafo') is None  # pylint: disable=protected-access


def test_valid_view_name_should_return_list():
    """
    Test valid view name to return list with date and month
    """
    now = datetime.now()
    months_and_years = [now.strftime('%m/%Y')]
    for times in range(1, 12):
        months_and_years.append(
            (now - relativedelta(months=times)).strftime('%m/%Y')
        )
    assert CardAction._return_view('month_year') == months_and_years # pylint: disable=protected-access
