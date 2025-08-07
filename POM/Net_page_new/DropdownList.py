import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes
from log.Log_Configuration import configure_logging


#下拉弹出框列表页
class DropdownList:

    def __init__(self, webdriver, star_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.star_element = star_element

    def listbox(self):
        xpath = './/ul[@class="el-scrollbar__view el-select-dropdown__list" and @role="listbox"]'
        listbox_element = self.new_driver.find_e(By.XPATH, xpath, self.star_element)
        if listbox_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 listbox_element 元素")
        logging.info(f"提示信息 listbox_element 属性:{all_attributes(listbox_element)}")
        return listbox_element

    # 对于只读属性的，选择需要的数据
    def get_data(self, option_name):
        # xpath = f'.//span[text() = "{option_name}"]/parent::li[@class="el-select-dropdown__item is-hovering"] role="option"'
        xpath = f'.//span[text() = "{option_name}"]/parent::li[@role="option"]'
        option_element = self.new_driver.find_e(By.XPATH, xpath, self.listbox())
        if option_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 el_tree_element 元素")
        logging.info(f"提示信息 el_tree_element 属性:{all_attributes(option_element)}")
        return option_element

    # 对于非只读属性的，搜索完选择第一行数据
    def drop_down_list_choose_01(self):
        xpath = f'.//li[not(contains(@style, "display: none"))]'
        choose_01_element = self.new_driver.find_e(By.XPATH, xpath, self.listbox())
        if choose_01_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 get_data_element 元素")
        logging.info(f"choose_01_element 属性:{all_attributes(choose_01_element)}")
        # print(all_attributes(choose_01_element))
        choose_01_element.click()
