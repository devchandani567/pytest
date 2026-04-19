import pytest
from PageObjects.Login import LoginPage
from selenium import webdriver
from Utilities.readProperties import Readconfig
from Utilities.customLogger import LogGen


class Test_001_Login :
    baseurl = Readconfig.getApplicationurl()
    username = Readconfig.getuserEmail()
    password = Readconfig.getuserPassword()

    logger = LogGen.loggen()

    @pytest.mark.sanity
    def test_HomePageTitle(self,setup):
        self.logger.info("**************Test_001_Login*******************")
        self.logger.info("**************Verifying HomePage Title*******************")
        self.driver=setup
        self.driver.get(self.baseurl)
        act_title=self.driver.title
        if act_title=="nopCommerce demo store. Login":
            assert True
            self.driver.close()
            self.logger.info("**************HomePage Title Passed*******************")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_HomePageTitle.png")
            self.driver.close()
            self.logger.error("**************HomePage Title Failed*******************")
            assert False

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_LoginPage(self,setup):
        self.logger.info("**************Test_001_Login*******************")
        self.logger.info("**************Verifying LoginPage*******************")
        self.driver=setup
        self.driver.get(self.baseurl)
        self.lp=LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        act_title = self.driver.title
        if act_title == "Dashboard / nopCommerce administration":
            assert True
            self.driver.close()
            self.logger.info("************** LoginPage Passed *******************")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_LoginPage.png")
            self.driver.close()
            self.logger.error("************** LoginPage Failed *******************")
            assert False






