import time

import allure
import pytest

from POM.Miracle_Page.log import LoginPageNew
from commons.utils import load_json
from module2.ChangePasswordPage import ChangePassword


# 个人信息-修改密码测试用例
@allure.epic("logo栏")
@allure.feature("修改密码")
@allure.story("修改账号密码")
@allure.title("输入不同的密码进行修改")
@pytest.mark.parametrize("psd,query_data,expected_results",
                        load_json(r'JSON\JSON_case\修改口令\修改口令_case.json'))
def test_change_pwd(login_driver,psd, query_data, expected_results):
    login = LoginPageNew(login_driver)
    login.json_login('060S', '分公司设备管理员', '白应德', psd)
    time.sleep(0.5)
    page2 = ChangePassword(login_driver)
    actual_results = page2.change_password(query_data)
    print(f'预期结果为：{expected_results}')
    print(f'实际结果为：{actual_results}')
    assert actual_results == expected_results

