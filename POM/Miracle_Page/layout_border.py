import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes
'''
#list_form= base.iframe.list_form()
#直接就是iframe
'''

#主列表页下面的明细页
class LayoutBorder:
    def __init__(self, webdriver,start=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.start = start

    def layout_border(self):
        xpath = f'.//div[@class="mini-layout-border"]'
        layout_border_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if layout_border_element is None:
            logging.warning(f"未能找到 layout_border_element 元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 layout_border_element 元素")
        logging.info(f"layout_border_element 属性: {all_attributes(layout_border_element)}")
        return layout_border_element

    #下方
    def south(self):
        xpath = f'.//div[@class="mini-layout-region mini-layout-region-south" and @id="south"]'
        south_element = self.new_driver.find_e(By.XPATH, xpath, self.layout_border())
        if south_element is None:
            logging.warning(f"未能找到 south_element 元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"south_element 属性: {all_attributes(south_element)}")
        return south_element

    #右面
    def center(self):
        xpath = f'.//div[@class="mini-layout-region mini-layout-region-center" and @id="center"]'
        center_element = self.new_driver.find_e(By.XPATH, xpath, self.layout_border())
        if center_element is None:
            logging.warning(f"未能找到 center_element 元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"south_element 属性: {all_attributes(center_element)}")
        return center_element

    def west(self):
        xpath = f'.//div[@class="mini-layout-region mini-layout-region-west" and @id="west"]'
        west_element = self.new_driver.find_e(By.XPATH, xpath, self.layout_border())
        if west_element is None:
            logging.warning(f"未能找到 west_element 元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"south_element 属性: {all_attributes(west_element)}")
        return west_element


    def region_body(self,start_element):
        xpath = f'.//div[@class="mini-layout-region-body "]'
        region_body_element = self.new_driver.find_e(By.XPATH, xpath, start_element)
        if region_body_element is None:
            logging.warning(f"未能找到 region_body_element 元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"region_body_element 属性: {all_attributes(region_body_element)}")
        return region_body_element

    def bottom_tabs(self):
        xpath = './/div[@class="mini-tabs clear-float mini-tabs-position-top" and @id="bottom-tabs"]'
        bottom_tabs_element = self.new_driver.find_e(By.XPATH, xpath, self.region_body(self.south()))
        if bottom_tabs_element is None:
            logging.warning(f"未能找到form_body元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到form_body元素")
        logging.info(f"bottom_tabs属性：{bottom_tabs_element.get_attribute('id')}")
        logging.info(f"bottom_tabs属性：{bottom_tabs_element.get_attribute('class')}")
        return bottom_tabs_element