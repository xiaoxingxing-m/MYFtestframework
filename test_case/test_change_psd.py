import logging
import time

import allure
import pytest
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from POM.Base.Base_page_operation import BasePageOperation
from POM.Miracle_Page.log import LoginPageNew
from commons.utils import load_json


# 个人信息-修改密码测试用例
@allure.epic("logo栏")
@allure.feature("修改密码")
@allure.story("修改账号密码")
@allure.title("输入不同的密码进行修改")
@pytest.mark.parametrize("psd,query_data,expected_results",
                        load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\修改口令\修改口令_case.json'))
def test_change_pwd(login_driver_new,psd, query_data, expected_results):
    # 将鼠标悬浮到登录名处
    element = (By.XPATH, '//*[@id="user-text"]')
    # 修改口令
    change_code_btn = (By.XPATH, '//*[@id="user-pwd"]/span')
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德', psd)
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    element1 = page.new_driver.find_e(*element)
    # element1 = login_driver.find_e(*element)
    ActionChains(login_driver_new).move_to_element(element1).perform()
    # 点击修改按钮
    page.new_driver.find_e(*change_code_btn).click()
    # 切换到修改密码弹出框iframe
    page.switch_to_drag_iframe()
    logging.info('已经切换到修改口令弹出框')
    edit_dict = {'原密码': {'ID': 'oldPwd'}, '新密码': {'ID': 'newPwd'}, '密码确认': {'ID': 'newRePwd'}}
    for i, j in query_data.items():
        element = page.table_input_class.input_box(edit_dict[i]['ID'])
        page.new_driver.element_send_keys(element, j)
    page.table_button_class.button('保存')
    actual_results = page.tip_message()
    # return msg
    assert actual_results == expected_results

# class ChangePassword(BasePageOperation):
#     # 将鼠标悬浮到登录名处
#     element = (By.XPATH, '//*[@id="user-text"]')
#     # 修改口令
#     change_code_btn = (By.XPATH, '//*[@id="user-pwd"]/span')
#
#     def __init__(self, webdriver):
#         super().__init__(webdriver)
#
#     def change_password(self, query_data):
#         # 将鼠标悬浮到人名处
#         element1 = self.new_driver.find_e(*self.element)
#         ActionChains(self.webdriver).move_to_element(element1).perform()
#         # 点击修改按钮
#         self.new_driver.find_e(*self.change_code_btn).click()
#         # 切换到修改密码弹出框iframe
#         self.switch_to_drag_iframe()
#         logging.info('已经切换到修改口令弹出框')
#         edit_dict = {'原密码': {'ID': 'oldPwd'}, '新密码': {'ID': 'newPwd'}, '密码确认': {'ID': 'newRePwd'}}
#         for i, j in query_data.items():
#             element = self.table_input_class.input_box(edit_dict[i]['ID'])
#             self.new_driver.element_send_keys(element, j)
#         self.table_button_class.button('保存')
#         msg = self.tip_message()
#         return msg
