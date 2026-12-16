from Pages.BasePage import BasePage

class HourlyStays(BasePage):
    def searchHourlyHotel(self, city):
        self.click("destination_XPATH")
        self.type("searchText_XPATH", city)
        self.click("selectLocation_XPATH")
        return self.click("searchButton_XPATH")
