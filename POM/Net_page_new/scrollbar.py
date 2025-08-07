import logging
import os

import pywinauto
from bs4 import BeautifulSoup
from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes, format_output


#滚动页面
class Scrollbar:
    def __init__(self, webdriver, start_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.start_element = start_element

    def scrollbar_box(self):
        xpath = './/div[@class="el-scrollbar"]'
        scrollbar_box_element = self.new_driver.find_e(By.XPATH, xpath, self.start_element)
        if scrollbar_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 scrollbar_box 元素")
        logging.info(f"提示信息 scrollbar_box 属性:{all_attributes(scrollbar_box_element)}")
        return scrollbar_box_element

    def scrollbar_wrap(self):
        # xpath = './/div[@class="el-select-dropdown__wrap el-scrollbar__wrap el-scrollbar__wrap--hidden-default"]'
        xpath = './/div[contains(@class,"el-scrollbar__wrap")]'
        scrollbar_wrap_element = self.new_driver.find_e(By.XPATH, xpath, self.scrollbar_box())
        if scrollbar_wrap_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 scrollbar_wrap_element 元素")
        logging.info(f"提示信息 scrollbar_wrap_element 属性:{all_attributes(scrollbar_wrap_element)}")
        return scrollbar_wrap_element

    def view(self):
        xpath = './/div[@class="el-scrollbar__view"]'
        view_element = self.new_driver.find_e(By.XPATH, xpath, self.scrollbar_box())
        if view_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 view_element 元素")
        logging.info(f"提示信息 view_element 属性:{all_attributes(view_element)}")
        return view_element

    def app_container(self):
        xpath = './/div[@class="app-container"]'
        app_container_element = self.new_driver.find_e(By.XPATH, xpath, self.view())
        if app_container_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 app_container_element 元素")
        logging.info(f"提示信息 app_container_element 属性:{all_attributes(app_container_element)}")
        return app_container_element


    '''
    列表页数据
    table_body
    '''
    #列表页数据
    def table_body(self):
        xpath = './/table[@class="el-table__body"]'
        table_body_element = self.new_driver.find_e(By.XPATH, xpath, self.view())
        if table_body_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 table_body_element 元素")
        logging.info(f"提示信息 table_body_element 属性:{all_attributes(table_body_element)}")
        return table_body_element

    # 选择第一行数据
    def choose_01(self):
        xpath = f'.//tbody//tr/td[1]'
        td_element = self.new_driver.find_e(By.XPATH, xpath, self.table_body())
        if td_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 td_element 元素")
        logging.info(f"td_element 属性:{all_attributes(td_element)}")
        td_element.click()

    #获取列表页数据
    def get_list_data(self, choose_list=None):
        # xpath = './/div[@class="el-scrollbar__view"]'
        # choose_data_element = self.new_driver.find_e(By.XPATH, xpath, self.body_wrapper())
        choose_data_element = self.view()
        element_html = choose_data_element.get_attribute('innerHTML')
        # 通过BeautifulSoup解析HTML
        soup = BeautifulSoup(element_html, 'lxml')
        table = soup.find('table')
        trs = table.select('tr.el-table__row')
        data = []
        for tr in trs:  # 遍历每一行
            tds = tr.find_all('td')
            filtered_tds = tds[1:-1]
            # 遍历每一列获取文本,strip=True  意思是空的数据不会乱码显示
            td_list = [format_output(td.get_text(strip=True)) for td in filtered_tds]
            data.append(td_list)
        if not choose_list:
            return data
        else:
            b = [b[choose_list + 1] for b in data]
            # 格式化输出b，数字，浮点数转化为对应的格式
            format_b = [format_output(s) for s in b]
            return format_b

    '''
    各子表
    父：class="el-tabs__content"
    '''
    #基础信息,aria-hidden="true" 表示不显示
    def pane_basic(self):
        xpath = './/div[@id="pane-basic" and @class="el-tab-pane"]'
        pane_basic_element = self.new_driver.find_e(By.XPATH, xpath, self.view())
        if pane_basic_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 pane_basic_element 元素")
        logging.info(f"提示信息 pane_basic_element 属性:{all_attributes(pane_basic_element)}")
        return pane_basic_element

    #子表
    def tab_panel(self):
        xpath = './/div[@class="el-tab-pane" and @aria-hidden="false"]'
        tab_panel_element = self.new_driver.find_e(By.XPATH, xpath, self.view())
        if tab_panel_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tab_panel_element 元素")
        logging.info(f"提示信息 tab_panel_element 属性:{all_attributes(tab_panel_element)}")
        return tab_panel_element






