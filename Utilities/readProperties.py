import configparser
config=configparser.RawConfigParser()
config.read("H:\AutomationProjectWithSeleniumInPiCharm\ParaBankWithPython\\Configurations\\config.ini")
#config.read(".\\Configurations\\config.ini")

class ReadConfig:

    @staticmethod
    def getApplicationUrl():
        url=config.get('settings','AppUrl')
        return url
    @staticmethod
    def getUserName():
        username=config.get('settings','username')
        return username

    @staticmethod
    def getpassword():
        password=config.get('settings','password')
        return password