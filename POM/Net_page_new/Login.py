import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import base64_api


class Login:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def log_box(self):
        xpath = '//div[@id="app"]/div[contains(@class, "login") and contains(@class, "flex")]'
        log_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if log_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到log_box_element元素")
        logging.info(f"log_box_element属性 class: {log_box_element.get_attribute('class')}")
        return log_box_element

    def items_center(self):
        xpath = './/div[contains(@class, "items-center") and contains(@class, "justify-around")]'
        items_center = self.new_driver.find_e(By.XPATH, xpath, parent_element=self.log_box())
        if items_center is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到items_center元素")
        logging.info(f"items_center属性 class: {items_center.get_attribute('class')}")
        return items_center

    def w_full(self):
        xpath = './/div[@class="w-full flex-1"]//form'
        w_full_element = self.new_driver.find_e(By.XPATH, xpath, parent_element=self.items_center())
        if w_full_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到w_full_element元素")
        logging.info(f"w_full_element属性 class: {w_full_element.get_attribute('class')}")
        return w_full_element

    def login_fields(self):
        xpath = './/div[contains(@class, "el-form-item") and contains(@class, "el-form-item--default")]'
        login_fields_element = self.new_driver.find_e(By.XPATH, xpath, parent_element=self.items_center())
        if login_fields_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到login_fields_element元素")
        logging.info(f"login_fields_element属性 class: {login_fields_element.get_attribute('class')}")
        return login_fields_element

    def login_field_name(self, name):
        xpath = f'.//input[@class="el-input__inner" and @placeholder="{name}"]'
        login_field_name_element = self.new_driver.find_e(By.XPATH, xpath, parent_element=self.w_full())
        if login_field_name_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到login_fields_element元素")
        logging.info(f"login_fields_element属性 class: {login_field_name_element.get_attribute('class')}")
        return login_field_name_element

    def img_pic(self):
        xpath = f'.//img[@alt="验证码"]'
        img_pic_element = self.new_driver.find_e(By.XPATH, xpath, parent_element=self.w_full())
        if img_pic_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到img_pic_element元素")
        logging.info(f"img_pic_element属性 class: {img_pic_element.get_attribute('class')}")
        img_pic_element.screenshot('验证码.png')

    def log_btn(self):
        xpath = f'.//div[@class="w-3/5"]//button'
        log_btn_element = self.new_driver.find_e(By.XPATH, xpath, parent_element=self.items_center())
        if log_btn_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到log_btn_element元素")
        logging.info(f"log_btn_element属性 class: {log_btn_element.get_attribute('class')}")
        log_btn_element.click()

    '''
    上面是元素
    下面是操作
    '''

    def login(self, username, password):
        # 使用 用户名和密码登录系统
        user_name = self.login_field_name('账号')
        user_name.send_keys(username)
        ser_name = self.login_field_name('密码')
        ser_name.send_keys(password)
        self.img_pic()
        code = base64_api()
        print(code)
        self.login_field_name('验证码').send_keys(code)
        self.log_btn()
