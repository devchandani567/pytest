from selenium import webdriver

#Page object class actions:
from selenium.webdriver.common.by import By

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.textbox_username_id = "Email"
        self.textbox_password_id = "Password"
        self.button_login = "//button[@type='submit']"
        self.button_logout_link_text = "Logout"

    def setUserName(self, username):
        self.driver.find_element(By.ID, self.textbox_username_id).clear()
        self.driver.find_element(By.ID, self.textbox_username_id).send_keys(username)

    def setPassword(self, password):
        self.driver.find_element(By.ID, self.textbox_password_id).clear()
        self.driver.find_element(By.ID, self.textbox_password_id).send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.button_login).click()

    def  clickLogout(self):
        self.driver.find_element(By.LINK_TEXT, self.button_logout_link_text).click()