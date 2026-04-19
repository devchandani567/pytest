import pytest
from PageObjects.Login import LoginPage
from selenium import webdriver
from Utilities.readProperties import Readconfig
from Utilities.customLogger import LogGen
from Utilities.ExcelUtils import ExcelUtils
import time

class Test_002_Login_DataDrivenTest :
    baseurl = Readconfig.getApplicationurl()
    path=".//TestData//DatadrivenLogin.xlsx"

    logger = LogGen.loggen()

    @pytest.mark.regresssion
    def test_Login_DDT(self,setup):
        self.logger.info("**************Test_002_Login_DataDrivenTest*******************")
        self.logger.info("**************Verifying LoginPage*******************")
        self.driver=setup
        self.driver.get(self.baseurl)
        self.lp=LoginPage(self.driver)
        self.rows=ExcelUtils.get_row_count(self.path,"Sheet1")
        print("no of rows in excel is :",self.rows)
        list_status=[]
        for r in range(2,self.rows+1):
            self.username=ExcelUtils.read_data(self.path,"Sheet1",r,1)
            self.password=ExcelUtils.read_data(self.path,"Sheet1",r,2)
            self.exp=ExcelUtils.read_data(self.path,"Sheet1",r,3)
            self.lp.setUserName(self.username)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(10)
            act_title = self.driver.title
            exp_title = "Dashboard / nopCommerce administration"

            if act_title == exp_title:
                if self.exp == "Pass":
                    self.logger.info("*******PASSED**********")
                    self.lp.clickLogout();
                    list_status.append("Pass")

                if self.exp == "Fail":
                    self.logger.info("*******FAILED**********")
                    self.lp.clickLogout();
                    list_status.append("Fail")

            elif act_title != exp_title:
                if self.exp == "Pass":
                    self.logger.info("*******Failed**********")

                    list_status.append("Fail")

                if self.exp == "Fail":
                    self.logger.info("*******Passed**********")

                    list_status.append("Pass")

        if "Fail" not in list_status:
            self.logger.info("*********Data_driveTest Passed ************")
            self.driver.close()
            assert True
        else:
            self.logger.error("*********Data_driveTest Failed ************")
            self.driver.close()
            assert False
        self.logger.info("************** DDT COMPLETED *******************");






