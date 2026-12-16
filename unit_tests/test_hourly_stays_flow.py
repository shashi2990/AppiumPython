from unittest.mock import Mock, call
from Pages.HourlyStays import HourlyStays

def test_hourly_search_uses_text_and_click_actions():
    page = HourlyStays(Mock())
    actions = Mock()
    page.click = actions.click
    page.type = actions.type
    page.clickIndex = actions.clickIndex
    page.searchHourlyHotel("Pune")
    assert actions.mock_calls == [
        call.click("destination_XPATH"),
        call.type("searchText_XPATH", "Pune"),
        call.click("selectLocation_XPATH"),
        call.click("searchButton_XPATH"),
    ]
