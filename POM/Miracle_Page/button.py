import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.iframe import IframeNew
from commons.decorator import time_decorator
from commons.utils import all_attributes


class Button:
    def __init__(self, webdriver, start=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.start = start

    def button(self, module_name=None, pic=False, module_id=None):
        """
        图片按钮，有的没有title,只有id 例如 保存
        """
        # 非图片按钮
        if not pic:
            # xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text() = "{module_name}"]'
            # 纯文字按钮没有icon属性
            xpath = f'.//span[contains(@class,"mini-button-text") and text() = "{module_name}"]'
            list_button_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
            if list_button_element is None:
                logging.warning(f"list_button方法未能找到元素: {xpath}")
                raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
            logging.info(f"list_button_element 属性: {all_attributes(list_button_element)}")
            list_button_element.click()
        # 图片按钮
        else:
            if module_id:
                xpath = f'.//a[@id="{module_id}"]'
            else:
                xpath = f'.//a[@title="{module_name}"]'
            list_button_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
            logging.info(f"list_button_element 属性: {all_attributes(list_button_element)}")
            list_button_element.click()

    def buttons(self):
        xpath = './/a[contains(@class, "mini-button")]'
        list_button_text_element = self.start.find_elements(By.XPATH, xpath)
        a = []
        for i in list_button_text_element:
            title = i.get_attribute("title")
            text = i.text
            if text and text != ' ':
                a.append(text)
            elif title:
                a.append(title)
        return a

    def button_split(self, button_name):
        xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text() = "{button_name}"]/following-sibling::span[1]'
        button_split_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if button_split_element is None:
            logging.warning(f"list_button方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"list_button_element 属性: {all_attributes(button_split_element)}")
        button_split_element.click()

    # 重置查询
    def reset_query(self):
        self.button_split("查询")
        xpath = './/div[@id="el_reset"]/div'
        iframe = IframeNew(self.webdriver)
        reset_2_button_element = self.new_driver.find_e(By.XPATH, xpath, iframe.menu_float())
        if reset_2_button_element is None:
            logging.warning(f"list_button方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"reset_2_button 属性: {all_attributes(reset_2_button_element)}")
        reset_2_button_element.click()

    # 上传数据按钮
    def upload_files(self, file_path):
        xpath = './/input[@id="select-file"]'
        upload_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if upload_element is None:
            logging.warning(f"upload_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到upload_element元素")
        logging.info(f"upload_element 属性: {all_attributes(upload_element)}")
        upload_element.send_keys(file_path)
