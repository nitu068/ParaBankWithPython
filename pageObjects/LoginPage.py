class LoginPage:
    def __init__(self,driver):
        self.driver=driver
    textbox_username_xpath="//input[@name='username']"
    textbox_password_xpath="//input[@name='password']"
    button_login_xpath="//input[@value='Log In']"

    def setUserName(self,username):
        self.driver.find_element("xpath",self.textbox_username_xpath).clear()
        self.driver.find_element("xpath",self.textbox_username_xpath).send_keys(username)

    def setPassword(self,password):
        self.driver.find_element("xpath",self.textbox_password_xpath).clear()
        self.driver.find_element("xpath",self.textbox_password_xpath).send_keys(password)

    def clickLogin(self):
        self.driver.find_element("xpath",self.button_login_xpath).click()