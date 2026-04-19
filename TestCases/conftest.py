from selenium import webdriver
import pytest
import time

@pytest.fixture()
def setup(browser):
    if browser =='Ie':
        driver = webdriver.Ie()
        print("--Launching Internet Explorer ------")
    elif browser == 'firefox':
        driver=webdriver.Firefox()
        print("--Launching Firefox -----")
    else:
        driver=webdriver.Chrome()
        return driver


def pytest_addoption(parser): #this will get the command from cli/hooks
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):# this will return browser value to setup method
    return request.config.getoption("--browser")

########################## HTML REPORTS ############################

# hook for adding environment info to the report

########################## HTML REPORTS ############################
from pytest_metadata.plugin import metadata_key

def pytest_configure(config):
    config.stash[metadata_key]["Project Name"] = "nop commerce"
    config.stash[metadata_key]["Module Name"] = "Customers"
    config.stash[metadata_key]["Tester Name"] = "Devanshu"

    # Remove unwanted fields
    config.stash[metadata_key].pop("JAVA_HOME", None)
    config.stash[metadata_key].pop("Plugins", None)
