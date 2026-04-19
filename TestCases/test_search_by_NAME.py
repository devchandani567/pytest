import time
import pytest
from PageObjects.Login import LoginPage
from PageObjects.add_new_customer import Add_customer
from PageObjects.search_customer import Search_customer
from Utilities.readProperties import Readconfig
from Utilities.customLogger import LogGen

class Test_SearchByName_005:
    baseurl = Readconfig.getApplicationurl()
    username = Readconfig.getuserEmail()
    password = Readconfig.getuserPassword()

    logger = LogGen.loggen()
    @pytest.mark.regression
    def test_searchbyNAME(self, setup):
        self.logger.info("***************TEST_005_STARTS*******************")
        self.driver = setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        self.lp = LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        self.logger.info("*******************Login Successful**************")

        self.logger.info("*************SEARCHING START******************")
        self.addcus = Add_customer(self.driver)
        self.addcus.click_customers_menu()
        self.addcus.click_customers_list_menu()

        self.logger.info("*************SEARCHING CUSTOMER BY EMAIL******************")
        search_cus=Search_customer(self.driver)
        search_cus.set_firstname("Steve")
        search_cus.set_lastname("Gates")
        search_cus.click_search()
        time.sleep(5)
        status=search_cus.search_CustomerbyName("Steve Gates")
        assert True == status
        self.logger.info("*************COMPLETED SEARCHING CUSTOMER BY NAME******************")
        self.driver.close()


