#下拉框数据
import logging
import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


#contains(@class, "flex")
#下拉数据内容
class Popper:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def popper_box(self):
        time.sleep(0.3)
        xpath = '//div[contains(@class, "el-popper") and @aria-hidden="false" and not(contains(@style, "display: none"))]'
        popper_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if popper_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到popper_box_element元素")
        logging.info(f"popper_box_element 属性:{all_attributes(popper_box_element)}")
        return popper_box_element

    #tree和非tree数据
    def dropdown(self):
        # xpath = './/div[@class="el-select-dropdown"]'
        xpath = './/div[contains(@class,"el-select-dropdown")]'
        dropdown_element = self.new_driver.find_e(By.XPATH, xpath,self.popper_box())
        if dropdown_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到dropdown_element 元素")
        logging.info(f"dropdown_element 属性:{all_attributes(dropdown_element)}")
        return dropdown_element



