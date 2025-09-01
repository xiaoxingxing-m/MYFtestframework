import allure
import pytest
import requests
import json
from POM.Miracle_Page.log import LoginPageNew
from POM.Miracle_Page.mini_tips import TipMessageNew
from commons.utils import load_json, save_cookies
from jsonpath import jsonpath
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
    log_page = LoginPageNew(login_driver_m)
    log_page.login_wrong("白应德", "sbgl.20231")
    tip_msg = TipMessageNew(login_driver_m)
    msg = tip_msg.get_reminder_msg()

    # page = Login(login_driver_m)
    # msg = page.login_wrong("白应德", "sbgl.20231")
    # print(msg)
    assert msg == "账号或密码错误"


@allure.epic("登录页")
@allure.feature("系统登录功能")
@allure.story("正常流程")
@allure.title("【{role}】角色登录系统后显示的模块")
@pytest.mark.parametrize("dept_id, role,expected_results", load_json(
    'JSON\JSON_case\登录功能\不同人员登录显示的不同模块_case.json'))
def test_login_right(login_driver_m, dept_id, role, expected_results):
    # 装备公司设备主管
    log_page = LoginPageNew(login_driver_m)
    # log_page.login_optimize(dept_id, role)
    log_page.json_login(dept_id, role)
    # 存储登录cookie，使用cookie抓取menu菜单
    cookies = save_cookies(login_driver_m)
    url3 = "http://172.16.80.101:8090/ptai/json/menu.do"
    # session = requests.Session()
    response = requests.post(url3, cookies=cookies)
    # a1 = response.content  # 返回的是json字符串
    a = json.loads(response.content)
    # menu_data格式为[ [],[],[],[] ]
    menu_data = [jsonpath(i, "$..text") for i in a]
    # 将其转化为[]
    menu_data2 = [item for sublist in menu_data for item in sublist]
    # 通过join用，拼接为字符串
    c = ','.join(menu_data2)
    log_page.log_out()
    # return str(c)
    print(c)
    assert c == expected_results

