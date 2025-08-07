import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes
from log.Log_Configuration import configure_logging

configure_logging()

#左侧单位树和右侧列表页
class ListBox:

    def __init__(self, webdriver, star_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.star_element = star_element

    def w_full(self):
        xpath = './/div[@class="w-full h-full flex justify-between"]'
        w_full_element = self.new_driver.find_e(By.XPATH, xpath, self.star_element)
        if w_full_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 w_full_element 元素")
        logging.info(f"w_full_element 属性:{all_attributes(w_full_element)}")
        return w_full_element

    # 单位树
    def left(self):
        # xpath = './/div[1]'
        xpath = './/div[contains(@class, "w-1/6")]'
        left_element = self.new_driver.find_e(By.XPATH, xpath, self.w_full())
        if left_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 left_element 元素")
        logging.info(f"left_element 属性:{all_attributes(left_element)}")
        return left_element

    # 数据
    def right(self):
        xpath = './/div[contains(@class, "pl-2")]'
        right_element = self.new_driver.find_e(By.XPATH, xpath, self.w_full())
        if right_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"right 属性:{all_attributes(right_element)}")
        return right_element

    # 左侧单位树数据（子：class="el-scrollbar"）
    def overflow(self):
        xpath = './/div[@class="flex-1 overflow-auto"]'
        overflow_element = self.new_driver.find_e(By.XPATH, xpath, self.left())
        if overflow_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 overflow_element 元素")
        logging.info(f"overflow 属性:{all_attributes(overflow_element)}")
        return overflow_element

    # 左侧单位树查询框
    def query_box(self):
        xpath = '//input[@class="el-input__inner"]'
        query_box_element = self.new_driver.find_e(By.XPATH, xpath, self.left())
        if query_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 query_box_element 元素")
        logging.info(f"query_box_element 属性:{all_attributes(query_box_element)}")
        return query_box_element

