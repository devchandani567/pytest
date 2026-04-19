from selenium.webdriver.common.by import By

import pytest
import time
from PageObjects import Login
from PageObjects import add_new_customer
from Utilities.readProperties import Readconfig
from Utilities.customLogger import LogGen
from PageObjects.Login import LoginPage
from PageObjects.add_new_customer import Add_customer
from Utilities.waits import Waits
import random
import string


class Test_003_Add_Customer:
    baseurl = Readconfig.getApplicationurl()
    username = Readconfig.getuserEmail()
    password = Readconfig.getuserPassword()
    logger = LogGen.loggen()
    @pytest.mark.sanity
    def test_add_customer(self,setup):
        self.logger.info("***************TEST_003_STARTS*******************")
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        self.lp = LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        
        self.logger.info("**********Login Successful************************")

        self.logger.info("*************ADD CUSTOMERS******************")
        self.addcus=Add_customer(self.driver)
        self.addcus.click_customers_menu()
        self.addcus.wait_for_page_load()
        self.addcus.click_customers_list_menu()
        self.addcus.wait_for_page_load()
        self.addcus.click_btn_add()

        self.logger.info("*************Providing Customers INFO***********")
        self.email=random_generator()+"@gmail.com"
        self.addcus.set_email(self.email)
        self.addcus.set_password("test123")
        self.addcus.set_firstname("Devanshu")
        self.addcus.set_lastname("Jha")
        self.addcus.click_radio_gender("male")
        self.addcus.set_company_name("Infosys")
        self.addcus.click_tax_icon()
        self.addcus.set_manager_vendor("Vendor 2")
        self.addcus.click_active_checkbox()
        self.addcus.set_content("This is my account")
        self.addcus.click_savebtn()
        self.logger.info("***********Saving Customer Info***************")

        self.logger.info("**************Start Validation************")


        self.logger.info("**********Validation Process Started************")
        self.msg=self.driver.find_element(By.TAG_NAME,"body").text
        print(self.msg)

        if 'customer has been added successfully.' in self.msg:
            assert True
            self.logger.info("********Customer added successfully************")

        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_add_customer.png")

            assert False
            self.logger.error("************customer not added**********")

            self.driver.close()
            self.logger.info("*************Test 003 completes*********")









def random_generator(size=8,chars=string.ascii_lowercase+string.digits):
    return "".join(random.choice(chars) for x in range(size))
