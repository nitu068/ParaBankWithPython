from selenium.webdriver.support.ui import Select
import time
class OpenNewAccount:
    def __init__(self,driver):
        self.driver=driver
    acc_type_dropdown_id="type"
    from_acc_dropdown_id="fromAccountId"
    btn_open_new_acc_xpath="//input[@value='Open New Account']"
    msg_for_acc_open_xpath="//p[normalize-space()='Congratulations, your account is now open.']"
    def selectAccountType(self,accType):
        acctype = self.driver.find_element("id",self.acc_type_dropdown_id)
        accTypeDrop = Select(acctype)
        # select by visible text
        time.sleep(1)
        accTypeDrop.select_by_visible_text(accType)
    def selectFromAccount(self,acc):
        fromAcc=self.driver.find_element("id",self.from_acc_dropdown_id)
        fromAccDrop=Select(fromAcc)
        time.sleep(1)
        fromAccDrop.select_by_visible_text(acc)
    def clickOpenNewAcc(self):
        self.driver.find_element("xpath",self.btn_open_new_acc_xpath).click()
        time.sleep(2)
    def isOpenAccMessageExist(self):
        try:
            message=self.driver.find_element("xpath",self.msg_for_acc_open_xpath).text
            print("message: ",message)
            if (message=="Congratulations, your account is now open."):
                return True
            else:
                return False
        except:
            print("error occured!!")


