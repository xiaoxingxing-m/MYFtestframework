import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from log.Log_Configuration import configure_logging

configure_logging()


#/index登录进来后页面
class Dashboard:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def dashboard_box(self):
        xpath = '//div[@class="dashboard-container"]'
        dashboard_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if dashboard_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 dashboard_box_element 元素")
        logging.info(f"dashboard_box_element 属性 class: {dashboard_box_element.get_attribute('class')}")
        return dashboard_box_element

    def vertical(self):
        xpath = './/section[@class="el-container is-vertical"]'
        vertical_element = self.new_driver.find_e(By.XPATH, xpath, self.dashboard_box())
        if vertical_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 vertical_element 元素")
        logging.info(f"vertical_element 属性 class: {vertical_element.get_attribute('class')}")
        return vertical_element

    def tabs_content(self):
        xpath = './/div[@class="el-tabs__content"]'
        tabs_content_element = self.new_driver.find_e(By.XPATH, xpath, self.vertical())
        if tabs_content_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tabs_content_element 元素")
        logging.info(f"tabs_content_element 属性 class: {tabs_content_element.get_attribute('class')}")
        return tabs_content_element

    def top(self):
        xpath = './/div[@class="el-tabs__header is-top"]//div[@class="el-tabs__nav is-top is-stretch"]'
        top_element = self.new_driver.find_e(By.XPATH, xpath, self.vertical())
        if top_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 top_element 元素")
        logging.info(f"log_box_element属性 class: {top_element.get_attribute('class')}")
        return top_element

    def erms(self):
        xpath = './/div[3]'
        erms_element = self.new_driver.find_e(By.XPATH, xpath, self.top())
        if erms_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 top_element 元素")
        logging.info(f"erms 属性 class: {erms_element.get_attribute('class')}")
        erms_element.click()

    def erms_02(self):
        xpath = './/span[@class="flex-1 text-1125 item-name" and text()="资产管理"]'
        erms_02_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_content())
        if erms_02_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 erms_02_element 元素")
        logging.info(f"erms_02_element 属性 class: {erms_02_element.get_attribute('class')}")
        erms_02_element.click()
