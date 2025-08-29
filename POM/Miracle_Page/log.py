import logging
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.main_fit import MainFitNew
# from POM.project.BaseUser import User
from POM.project.BaseUser2 import User



class LoginPageNew:
    ipt_username = (By.XPATH, '//*[@id="j_username$text"]')
    # 输入密码
    ipt_password = (By.XPATH, '//*[@id="j_password$text"]')
    # 点击登录按钮
    btn_login = (By.XPATH, '//*[@id="btnLogin"]')

    # 退出按钮
    btn_logout = (By.XPATH, '//li[@id="btn-logout"]')

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def login(self, username, psd):
        # 使用 用户名和密码登录系统
        self.new_driver.send_keys(*LoginPageNew.ipt_username, username)
        self.new_driver.send_keys(*LoginPageNew.ipt_password, psd)
        self.new_driver.find_e(*LoginPageNew.btn_login).click()
        main = MainFitNew(self.webdriver)
        main.menu_style()

    def login2(self, username, psd='Sbgl.2023'):
        # 使用 用户名和密码登录系统
        self.new_driver.send_keys(By.XPATH, '//*[@id="username"]', username)
        self.new_driver.send_keys(By.XPATH, '//*[@id="password"]', psd)
        self.new_driver.find_e(By.XPATH, '//input[@name="submit"]').click()
        # main = MainFit(self.webdriver)
        # main.menu_style()

    def login_wrong(self, username, psd):
        self.new_driver.send_keys(*LoginPageNew.ipt_username, username)
        self.new_driver.send_keys(*LoginPageNew.ipt_password, psd)
        self.new_driver.find_e(*LoginPageNew.btn_login).click()

    def json_login(self, dept_id, role, log_name=None, psd='Sbgl.2023', ):
        if not isinstance(dept_id, (str, int)) or not isinstance(role, str):
            logging.error("dept_id 或 role 参数类型不合法")
            return
        # 调用只获取一个user的方法
        # user_name = find_user(dept_id=dept_id, role=role, log_name=log_name)
        user_name = User.find_user(dept_id=dept_id, role=role, log_name=log_name)
        print(f'部门ID：{dept_id}，角色：{role}，用户：{user_name}')
        # print(f'当前登录用户密码为:{psd}')
        if user_name:
            self.login(user_name, psd=psd)
            return user_name
        else:
            logging.error(f"当前角色{role}下没有用户")
            raise f"当前的角色没有用户"
    # 退出系统
    def log_out(self):
        self.webdriver.switch_to.default_content()
        self.new_driver.find_e(*LoginPageNew.btn_logout).click()

    # def login_optimize(self, dept_id, role, log_name=None):
    #     if not isinstance(dept_id, (str, int)) or not isinstance(role, str):
    #         logging.error("dept_id 或 role 参数类型不合法")
    #         return
    #     # users = User(dept_id, role)
    #     # # 调用只获取一个user的方法
    #     # user_name = users.chose_user(log_name)
    #     user_name = User.find_user(dept_id=dept_id, role=role, log_name=log_name)
    #     logging.info(f'当前登录用户为:{user_name}')
    #     if user_name:
    #         self.login(user_name, psd='Sbgl.2023')
    #     else:
    #         logging.error(f"没有用户")
