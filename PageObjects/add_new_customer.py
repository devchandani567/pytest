import time
import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class Add_customer:


    link_menu_customer_xpath="//a[@href='#']//p[contains(text(),'Customers')]"
    link_menulist_customer_xpath="//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
    btn_add_xpath="//a[normalize-space()='Add new']"
    textbox_Email_xpath="//input[@id='Email']"
    textbox_Password_xpath="//input[@id='Password']"
    textbox_Firstname_xpath="//input[@id='FirstName']"
    textbox_lastname_xpath="//input[@id='LastName']"
    rd_male_xpath="//input[@id='Gender_Male']"
    rd_female_xpath="//input[@id='Gender_Female']"
    txt_company_name_xpath="//input[@id='Company']"
    checkbox_tax_xpath="//input[@id='IsTaxExempt']"
    txt_customer_role_xpath="//ul[@id='select2-SelectedCustomerRoleIds-results']"
    listitem_Administrators_xpath="//li[@title='Administrators']"
    listitem_forum_moderators_xpath="//li[@title='Forum Moderators']"
    listitem_registered_xpath="//li[@title='Registered']"
    listitem_vendors_xpath="//li[@title='Vendors']"
    listitem_guest_xpath="//li[@title='Guests']"
    drp_manager_vendor_xpath="//select[@id='VendorId']"
    checkbox_active_xpath="//input[@id='Active']"
    checkbox_customer_must_change_password_xpath="//input[@id='MustChangePassword']"
    txt_admin_content_xpath="//textarea[@id='AdminComment']"
    btn_save_xpath="//button[@name='save']"

    def __init__(self,driver):
        self.driver=driver

    def is_captcha_present(self):
        return "unusual traffic" in self.driver.page_source.lower()

    def wait_for_page_load(self):
        self.driver.implicitly_wait(10)


    def click_customers_menu(self):
        self.driver.find_element(By.XPATH,self.link_menu_customer_xpath).click()

    def click_customers_list_menu(self):
        self.driver.find_element(By.XPATH,self.link_menulist_customer_xpath).click()
    time.sleep(5)
    def click_btn_add(self):
        self.driver.find_element(By.XPATH,self.btn_add_xpath).click()

    def set_email(self,username):
        self.driver.find_element(By.XPATH, self.textbox_Email_xpath).send_keys(username)

    def set_password(self,password):
        self.driver.find_element(By.XPATH, self.textbox_Password_xpath).send_keys(password)

    def set_firstname(self,firstname):
        self.driver.find_element(By.XPATH,self.textbox_Firstname_xpath).send_keys(firstname)

    def set_lastname(self, lastname):
        self.driver.find_element(By.XPATH,self.textbox_lastname_xpath).send_keys(lastname)

    def click_radio_gender(self,gender):
        if gender =="male":
            self.driver.find_element(By.XPATH,self.rd_male_xpath).click()

        if gender =="female":
            self.driver.find_element(By.XPATH,self.rd_female_xpath).click()

    def set_company_name(self,companyname):
        self.driver.find_element(By.XPATH,self.txt_company_name_xpath).send_keys("companyname")

    def click_tax_icon(self):
        self.driver.find_element(By.XPATH,self.checkbox_tax_xpath).click()

    def select_customer_role(self, role):
        self.driver.find_element(By.XPATH,self.txt_customer_role_xpath).click()
        time.sleep(3)
        if role =="Registered":
            self.lstitem = self.driver.find_element(By.XPATH,self.listitem_registered_xpath)

        elif role=="Administartors":
            self.lstitem = self.driver.find_element(By.XPATH,self.listitem_Administrators_xpath)

        elif role =="Guests":
            time.sleep(5)
            self.driver.find_element(By.XPATH,"//li[@title='Registered']//span[@role='presentation'][normalize-space()='×']").click()
            self.lstitem=self.driver.find_element(By.XPATH,"self.listitem_guest_xpath")


        elif role =="Registered":
            self.lstitem = self.driver.find_element(By.XPATH,"self.listitem_registered_xpath")

        elif role=="Vendor":
            self.lstitem=self.driver.find_element(By.XPATH,self.listitem_vendors_xpath)

        else:
            self.lstitem = self.driver.find_element(By.XPATH, self.listitem_guest_xpath)
        time.sleep(3)
        #self.lstitem.click()
        self.driver.execute_script("arguments[0].click :",self.lstitem)

    def set_manager_vendor(self,value):
        drp=Select(self.driver.find_element(By.XPATH,self.drp_manager_vendor_xpath))
        drp.select_by_visible_text(value)


    def click_active_checkbox(self):

        self.driver.find_element(By.XPATH,self.checkbox_active_xpath).click()

    def click_change_password(self):
        self.driver.find_element(By.XPATH, self.checkbox_customer_must_change_password_xpath).click()

    def set_content(self,content):
        self.driver.find_element(By.XPATH,self.txt_admin_content_xpath).send_keys(content)

    def click_savebtn(self):
        self.driver.find_element(By.XPATH,self.btn_save_xpath).click()




















