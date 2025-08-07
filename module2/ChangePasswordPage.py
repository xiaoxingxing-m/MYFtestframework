import logging
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from POM.Base.Base_page_operation import BasePageOperation

from POM.Miracle_Page.table import TableNew



class ChangePassword(BasePageOperation):
    # 将鼠标悬浮到登录名处
    element = (By.XPATH, '//*[@id="user-text"]')
    # 修改口令
    change_code_btn = (By.XPATH, '//*[@id="user-pwd"]/span')

    def __init__(self, webdriver):
        super().__init__(webdriver)

    def change_password(self,query_data):
        # 将鼠标悬浮到人名处
        element1 = self.new_driver.find_e(*self.element)
        ActionChains(self.webdriver).move_to_element(element1).perform()
        # 点击修改按钮
        self.new_driver.find_e(*self.change_code_btn).click()
        # 切换到修改密码弹出框iframe
        self.switch_to_drag_iframe()
        logging.info('已经切换到修改口令弹出框')
        edit_dict = {'原密码': {'ID':'oldPwd'},'新密码': {'ID':'newPwd'},'密码确认': {'ID':'newRePwd'}}
        table = TableNew(self.webdriver, parent_element=None)
        for i, j in query_data.items():
            element = table.list_textbox(edit_dict[i]['ID'])
            self.new_driver.element_send_keys(element, j)
        table.table_button()
        # tip_msg = TipMessageNew(self.webdriver)
        msg = self.tip_message()
        return msg
