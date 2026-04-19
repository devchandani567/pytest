import configparser
config=configparser.RawConfigParser()
config.read(".\\Configuration\\config.ini")

class Readconfig:

    @staticmethod
    def getApplicationurl():
        url=config.get("Common info","baseurl")
        return url
    @staticmethod
    def getuserEmail():
        username= config.get("Common info", "userEmail")
        return username

    @staticmethod
    def getuserPassword():
        password = config.get("Common info", "password")
        return password