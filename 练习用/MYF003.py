import time

from selenium import webdriver

from POM2.Base.Base_field_attribute import FieldAttribute
from POM2.Base.Base_page_operation import BasePageOperationNew
from POM2.Base.edit_page_operation import EditPage
from POM2.Base.list_page_operation import QueryPage
from POM2.Miracle_Page.log import LoginPageNew


def driver1():
    driver = webdriver.Chrome()
    driver.get("http://172.16.80.101:8090/ptai/main.do")
    driver.maximize_window()
    return driver

driver=driver1()
login = LoginPageNew(driver)
login.json_login('060S', '分公司设备管理员', '白应德')
time.sleep(1)
base = BasePageOperationNew(driver)
base.switch_to_module_iframe('项目管理,年计划提报')
json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\年计划\年计划.json'
query_page = QueryPage(driver, json_path)
query_page.list_input(['list'], 计划类型='小修', 编制人='白应德',计划状态= '草稿')
base.list_form.list_button_class('查询')
base.list_form.list_button_class('查看')
base.switch_to_edit_iframe()

base.foot_tabs.click_tabs('明细')
base.switch_to_foot_tabs_iframe()
print(base.list_form.list_button_text())
base.list_form.list_button_class('新增')
base.switch_to_edit_iframe()
print(base.edit_form.all_input_box_properties())

