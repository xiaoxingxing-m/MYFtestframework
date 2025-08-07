import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.iframe import IframeNew
from commons.utils import all_attributes


class EditLayoutNew:

    def __init__(self, webdriver, parent_element=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.parent_element = parent_element

    # 获取父元素
    def mini_fit(self):
        iframe = IframeNew(self.webdriver)
        mini_fit = iframe.mini_fit()
        if mini_fit is None:
            raise NoSuchElementException(f"🚀🚀元素未找到：{mini_fit}.")
        logging.info(f"成功获取到 edit_layout_element 元素")
        logging.info(f"edit_layout_element 属性：{all_attributes(mini_fit)}")
        return mini_fit

    def edit_layout(self):
        xpath = './/div[@class="mini-layout-2" and @id="edit-layout"]'
        edit_layout_element = self.new_driver.find_e(By.XPATH, xpath, self. mini_fit())
        if edit_layout_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_layout_element 元素")
        logging.info(f"edit_layout_element 属性：{all_attributes(edit_layout_element)}")
        return edit_layout_element

    # 右侧有子表的
    def edit_tabs_position(self):
        xpath = './/div[@class="mini-tabs mini-tabs-2 mini-tabs-position-top" and @id="edit-tabs"]'
        edit_tabs_element = self.new_driver.find_e(By.XPATH, xpath, self.edit_layout())
        if edit_tabs_element is None:
            logging.warning(f"edit_tabs_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_tabs_element 元素")
        logging.info(f"edit_tabs_position 属性：{all_attributes(edit_tabs_element)}")
        return edit_tabs_element

    # 右侧无子表的
    def edit_tabs(self):
        xpath = './/div[@class="mini-tabs-2" and @id="edit-tabs"]'
        edit_tabs_element = self.new_driver.find_e(By.XPATH, xpath, self.edit_layout())
        if edit_tabs_element is None:
            logging.warning(f"edit_tabs_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_tabs 元素")
        logging.info(f"edit_tabs_element属性：{all_attributes(edit_tabs_element)}")
        return edit_tabs_element
