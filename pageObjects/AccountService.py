class AccountService:
    def __init__(self, driver):
        self.driver = driver
    message_xpath="//h2[normalize-space()='Account Services']"
    logout_btn_xpath="//a[normalize-space()='Log Out']"
    open_new_ac_xpath="//a[normalize-space()='Open New Account']"
    def isAccountServicePaseExist(self):
        try:
            message=self.driver.find_element("xpath",self.message_xpath).text
            print("message: ",message)
            if (message=="Account Services"):
                return True
            else:
                return False
        except:
            print("error occured!!")
    def clickLogout(self):
        self.driver.find_element("xpath",self.logout_btn_xpath).click()
    def clickOpenAccount(self):
        self.driver.find_element("xpath",self.open_new_ac_xpath).click()
