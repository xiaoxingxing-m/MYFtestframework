import json
import requests
from jsonpath import jsonpath

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.log import LoginPageNew
from POM.Miracle_Page.mini_tips import TipMessageNew
from commons.utils import save_cookies


class Login:
    # 登录后每个模块的名称
    def __init__(self,webdriver):
        self.webdriver = webdriver
        self.new_driver =Find(self.webdriver)

    # 定义用例脚本执行的流程方法：
    def login_right(self, dept_id, role):
        # 点击登录按钮
        log_page= LoginPageNew(self.webdriver)
        # log_page.login_optimize(dept_id, role)
        log_page.json_login(dept_id, role)
        # 存储登录cookie，使用cookie抓取menu菜单
        cookies = save_cookies(self.webdriver)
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
        return str(c)

    def login_wrong(self, username, password):
        # 点击登录按钮
        log_page= LoginPageNew(self.webdriver)
        log_page.login_wrong(username, password)
        tip_msg = TipMessageNew(self.webdriver)
        msg = tip_msg.get_reminder_msg()
        return msg
