import allure
import pytest

from commons.utils import load_json
from module2.LoginPage import Login

'''
预期结果：expected_results
实际结果：actual_results
断言：预期结果==实际结果（不要写反了）
'''
# 输入错误的账号密码
@allure.epic("登录页")
@allure.feature("系统登录功能")
@allure.story("异常流程")
@allure.title("使用错误的密码登录")
@pytest.mark.test
def test_login_wrong(login_driver_m):
    page = Login(login_driver_m)
    msg = page.login_wrong("白应德", "sbgl.20231")
    print(msg)
    assert msg == "账号或密码错误"
@allure.epic("登录页")
@allure.feature("系统登录功能")
@allure.story("正常流程")
@allure.title("【{role}】角色登录系统后显示的模块")
@pytest.mark.parametrize("dept_id, role,expected_results", load_json(
    'JSON\JSON_case\登录功能\不同人员登录显示的不同模块_case.json'))
def test_login_right(login_driver_m, dept_id, role,expected_results):
    #装备公司设备主管
    # new_driver = Find(login_driver_m)
    page = Login(login_driver_m)
    actual_results = page.login_right(dept_id, role)
    print(f"当前登录的角色：{role}")
    print(f"实际结果是：{actual_results}")
    print(f"预期结果是：{expected_results}")
    assert expected_results == actual_results
