from selenium import webdriver
from selenium.webdriver.common.by import By

class Search_customer:

    txt_Email_id="SearchEmail"
    txt_firstname_id="SearchFirstName"
    txt_lastname_id="SearchLastName"
    btn_search_id="search-customer"

    tble_table_xpath="//table[@id='customers-grid']"
    tble_Rows_xpath="//table[@id='customers-grid']//tbody/tr"
    tble_column_xpath="//table[@id='customers-grid']//tbody/tr/td"


    def __init__(self,driver):
        self.driver=driver

    def set_email(self,email):
        self.driver.find_element(By.ID,self.txt_Email_id).clear()
        self.driver.find_element(By.ID, self.txt_Email_id).send_keys(email)

    def set_firstname(self,firstname):
        self.driver.find_element(By.ID,self.txt_firstname_id).clear()
        self.driver.find_element(By.ID, self.txt_firstname_id).send_keys(firstname)

    def set_lastname(self,lastname):
        self.driver.find_element(By.ID,self.txt_lastname_id).clear()
        self.driver.find_element(By.ID, self.txt_lastname_id).send_keys(lastname)

    def click_search(self):
        self.driver.find_element(By.ID,self.btn_search_id).click()

    def get_no_of_rows(self):
        return len(self.driver.find_element(By.XPATH,self.tble_Rows_xpath))

    def get_no_of_columns(self):
        return len(self.driver.find_element(By.XPATH,self.tble_column_xpath))


    def search_CustomerbyEmail(self,email):
        flag=False
        for r in range(1,self.get_no_of_rows()+1):
            table=self.driver.find_element(By.XPATH,self.tble_table_xpath)
            email_id=table.self.driver.find_element(By.XPATH,"//table[@id='customers-grid']//tbody/tr["+str(r)+"]/td[2]").text
            if email_id == email :
                flag =True
                break
            return flag

    def search_CustomerbyName(self, Name):
        flag = False
        for r in range(1, self.get_no_of_rows() + 1):
            table = self.driver.find_element(By.XPATH, self.tble_table_xpath)
            name = table.self.driver.find_element(By.XPATH, "//table[@id='customers-grid']//tbody/tr[" + str(r) + "]/td[2]").text
            if name == Name:
                flag = True
                break
            return flag






