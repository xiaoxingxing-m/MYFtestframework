import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes

'''
class="mini-tabs-table"
---class="mini-tabs-scrollCt"(标签)
---class="mini-tabs-bodys mini-tabs-body-top"(body)
------class="mini-tabs-body" and display:none()
--------iframe
-----------class="mini-fit"
'''
from log.Log_Configuration import configure_logging

# 调用日志配置函数
configure_logging()


class TabsTableNew:
    def __init__(self, webdriver, parent_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.parent_element = parent_element


    def tabs_table(self):
        xpath = './/table[@class="mini-tabs-table"]'
        tabs_table_element = self.new_driver.find_e(By.XPATH, xpath, self.parent_element)
        if tabs_table_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到tabs_scroll_element元素")
        logging.info(f"tabs_table_element 属性：{all_attributes(tabs_table_element)}")
        return tabs_table_element

    # 标签页
    def tabs_scroll(self):
        xpath = './/div[@class="mini-tabs-scrollCt"]'
        tabs_scroll_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_table())
        if tabs_scroll_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到tabs_scroll_element元素")
        logging.info(f"tabs_scroll_element 属性：{all_attributes(tabs_scroll_element)}")
        return tabs_scroll_element

    # body
    # 如果body下是列表页结构是minifit-iframe-form/id="list-form"，
    # 如果是编辑页则是form//id="edit-form"
    def tabs_boys(self):
        xpath = './/div[@class="mini-tabs-bodys mini-tabs-body-top"]'
        tabs_boys_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_table())
        if tabs_boys_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到tabs_boys_element元素")
        logging.info(f"tabs_boys_element 属性：{all_attributes(tabs_boys_element)}")
        return tabs_boys_element

    # 查询到显示iframe
    # 需要手动切换iframe
    def tab_iframe(self):
        xpath = './/div[contains(@class, "mini-tabs-body") and  not(contains(@style, "display: none"))]//iframe'
        iframe_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_boys())
        if iframe_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到iframe_element元素")
        logging.info(f"tab_iframe_element属性：{iframe_element.get_attribute('src')}")
        logging.info(f"tab_iframe_element 属性：{all_attributes(iframe_element)}")
        return iframe_element

    '''
    上面是元素
    下面是操作
    '''

    # 切换标签页
    def click_tabs(self, tabs_name):
        xpath = f'.//div[@class="mini-tabs-headers mini-tabs-header-top"]//table[@class="mini-tabs-header"]//span[@class="mini-tab-text" and text() = "{tabs_name}"]/parent::td'
        tab_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_scroll())
        if tab_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 、tab_element元素")
        logging.info(f"tab_element属性：{tab_element.get_attribute('class')}")
        return tab_element.click()
