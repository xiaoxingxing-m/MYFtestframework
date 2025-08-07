import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes

#客车系统，列表页中列表页
class NavTabs:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def nav_tabs_custom(self):
        xpath = '//div[@class="nav-tabs-custom"]'
        nav_tabs_custom_element = self.new_driver.find_e(By.XPATH, xpath)
        if nav_tabs_custom_element is None:
            logging.warning(f" nav_tabs_custom_element 未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 panel_viewport_element 元素")
        logging.info(f"nav_tabs_custom_element 属性: {all_attributes(nav_tabs_custom_element)}")
        return nav_tabs_custom_element


    def nav_tabs(self):
        xpath = './/ul[@class="nav nav-tabs" and @id="tab"]'
        nav_tabs_element = self.new_driver.find_e(By.XPATH, xpath,self.nav_tabs_custom())
        if nav_tabs_element is None:
            logging.warning(f" nav_tabs_element 未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 nav_tabs_element 元素")
        logging.info(f"nav_tabs_element 属性: {all_attributes(nav_tabs_element)}")
        return nav_tabs_element

    def tab_content(self):
        xpath = './/div[@class="tab-content" and @id="tabinfo"]'
        tab_content_element = self.new_driver.find_e(By.XPATH, xpath,self.nav_tabs_custom())
        if tab_content_element is None:
            logging.warning(f" tab_content_element 未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tab_content_element 元素")
        logging.info(f"tab_content_element 属性: {all_attributes(tab_content_element)}")
        return tab_content_element

    '''
    '''
    def nav_tab_button(self,tab_name):
        xpath = f'.//a[@class="menuself" and text()="{tab_name}"]'
        nav_tab_button_element = self.new_driver.find_e(By.XPATH, xpath,self.nav_tabs())
        if nav_tab_button_element is None:
            logging.warning(f" nav_tab_button_element 未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 nav_tab_button_element 元素")
        logging.info(f"nav_tab_button_element 属性: {all_attributes(nav_tab_button_element)}")
        nav_tab_button_element.click()

    def nav_tab_iframe(self):
        xpath = f'.//div[@class="tab-pane active"]/iframe'
        nav_tab_iframe_element = self.new_driver.find_e(By.XPATH, xpath, self.tab_content())
        if nav_tab_iframe_element is None:
            logging.warning(f" nav_tab_iframe_element 未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 nav_tab_iframe_element 元素")
        logging.info(f"nav_tab_iframe_element 属性: {all_attributes(nav_tab_iframe_element)}")
        return nav_tab_iframe_element
