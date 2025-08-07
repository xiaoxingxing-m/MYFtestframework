import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes

# 提示信息 以及 导入的下拉选择
class Msg:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def msg_box(self):
        xpath = '//div[contains(@class, "el-message") and @id]'
        msg_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if msg_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 msg_box_element 元素")
        logging.info(f"提示信息msg_box_element 属性:{all_attributes(msg_box_element)}")
        return msg_box_element

    def popper_box(self):
        xpath = '//div[starts-with(@id, "el-popper-container")]'
        popper_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if popper_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 popper_box_element 元素")
        logging.info(f"下拉显示内容 popper_box_element 属性:{all_attributes(popper_box_element)}")
        return popper_box_element


    def popper_button(self,button_name):
        xpath = f'.//li[@class="el-dropdown-menu__item"]//span[text()="{button_name}"'
        popper_button_element = self.new_driver.find_e(By.XPATH, xpath,self.popper_box())
        if popper_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 popper_button_element 元素")
        logging.info(f"下拉显示内容 popper_button_element 属性:{all_attributes(popper_button_element)}")
        popper_button_element.click()

    def msg_text(self):
        xpath = './/p[@class="el-message__content"]'
        msg_text_element = self.new_driver.find_e(By.XPATH, xpath, self.msg_box())
        if msg_text_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 msg_text_element 元素")
        logging.info(f"提示信息文本msg_text_element 属性:{all_attributes(msg_text_element)}")
        return msg_text_element.text