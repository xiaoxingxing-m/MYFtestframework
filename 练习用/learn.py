import time

from selenium import webdriver

from POM2.Base.Base_field_attribute import FieldAttribute
from POM2.Base.Base_page_operation import BasePageOperationNew
from POM2.Base.edit_page_operation import EditPage
from POM2.Base.list_page_operation import QueryPage
from POM2.Miracle_Page.log import LoginPageNew

def driver1():
    driver = webdriver.Chrome()
    # driver.get("http://172.16.80.101:8090/ptai/login.do")
    driver.get("http://172.16.80.101:8090/ptai/main.do")
    driver.maximize_window()
    return driver

driver = driver1()
base = BasePageOperationNew(driver)
a = LoginPageNew(driver)
a.login('梁建桐','Sbgl.2023')
base.switch_to_module_iframe('设备基础管理,设备台账,生产设备总台账')
base.list_form.load_data()
print(base.list_form.get_list_data())