import logging
import re

from bs4 import BeautifulSoup
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from POM.Base.Base_find_element import Find
from commons.utils import all_attributes, format_output


class ListPage:

    def __init__(self, webdriver, star_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.star_element = star_element

    def buttons_bar(self):
        xpath = './/div[@class="el-row mb-1"]'
        buttons_bar_element = self.new_driver.find_e(By.XPATH, xpath, self.star_element)
        if buttons_bar_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 buttons_bar_element 元素")
        logging.info(f"buttons_bar_element 属性:{all_attributes(buttons_bar_element)}")
        return buttons_bar_element

    # el-table--fit
    def data_box(self):
        xpath = './/div[contains(@class, "el-table--fit")]'
        data_box_element = self.new_driver.find_e(By.XPATH, xpath, self.star_element)
        if data_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 data_box_element 元素")
        logging.info(f"data_box_element 属性:{all_attributes(data_box_element)}")
        return data_box_element

    # 列表页下面的子表
    def detailed_box(self):
        xpath = './/div[contains(@class, "el-tabs--top")]'
        detailed_box_element = self.new_driver.find_e(By.XPATH, xpath, self.star_element)
        if detailed_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 data_box_element 元素")
        logging.info(f"detailed_box_element 属性:{all_attributes(detailed_box_element)}")
        return detailed_box_element

    '''
    按钮栏操作
    '''

    # 右侧的数据统计框
    def pagination(self):
        xpath = f'.//div[@class="pagination-container"]'
        pagination_element = self.new_driver.find_e(By.XPATH, xpath, self.buttons_bar())
        if pagination_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 pagination_element 元素")
        logging.info(f"pagination_element 属性:{all_attributes(pagination_element)}")
        return pagination_element

    # 获取页面跳转的最后一页
    def el_pager(self):
        xpath = f'.//ul[@class="el-pager"]//li[last()]'
        el_pager_element = self.new_driver.find_e(By.XPATH, xpath, self.pagination())
        if el_pager_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 pagination_element 元素")
        logging.info(f"pagination_element 属性:{all_attributes(el_pager_element)}")
        text = el_pager_element.get_attribute("aria-label")
        parts = text.split()
        page_number = int(parts[1])  # 取第二部分并转为整数
        print(page_number)
        return page_number

    # 列表页所有按钮
    def list_buttons_old(self):
        xpath = './/div[@class="el-col el-col-1.5 is-guttered"]'
        list_buttons = self.buttons_bar()
        input_msgs_elements = list_buttons.find_elements(By.XPATH, xpath)
        if input_msgs_elements is None:
            logging.warning(f"edit_fields_elements方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到input_msgs_elements元素")
        c = []
        for i in input_msgs_elements:
            xpath = f'.//button[@type="button"]//span'
            button_name = self.new_driver.find_e(By.XPATH, xpath, i)
            c.append(button_name.text)
        # c = [i.text for i in input_msgs_elements if i.text]
        return c

    def list_buttons(self):
        xpath = './/div[@class="el-col el-col-1.5 is-guttered"]//button[@type="button"]'
        list_buttons = self.buttons_bar()
        input_msgs_elements = list_buttons.find_elements(By.XPATH, xpath)
        if input_msgs_elements is None:
            logging.warning(f"edit_fields_elements方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到input_msgs_elements元素")
        c = []
        for i in input_msgs_elements:
            xpath = f'.//span'
            button_name = self.new_driver.find_e(By.XPATH, xpath, i)
            if button_name :
                c.append(button_name.text)
                # print(all_attributes(button_name))
            else:
                pass
            # c.append(button_name.text)
        # c = [i.text for i in input_msgs_elements if i.text]
        return c

    # 获取按钮属性（字体颜色大小）
    def button_attribute(self, button_name):
        xpath = f'.//span[normalize-space()= "{button_name}"]'
        button_attribute_element = self.new_driver.find_e(By.XPATH, xpath, self.buttons_bar())
        if button_attribute_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 button_attribute_element 元素")
        logging.info(f"button_attribute_element 属性:{all_attributes(button_attribute_element)}")
        return button_attribute_element

    # 列表页的各种按钮
    def button(self, button_name):
        xpath = f'.//span[normalize-space()= "{button_name}"]'
        button_element = self.new_driver.find_e(By.XPATH, xpath, self.buttons_bar())
        if button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 button_element 元素")
        logging.info(f"button_element 属性:{all_attributes(button_element)}")
        button_element.click()

    # 下一页上一页
    def btn_next(self, button_name):
        xpath = f'.//div[@class="pagination-container"]//button[@type="button" and @aria-label="{button_name}"]'
        btn_next_element = self.new_driver.find_e(By.XPATH, xpath, self.buttons_bar())
        if btn_next_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 btn_next_element 元素")
        logging.info(f"btn_next_element 属性:{all_attributes(btn_next_element)}")
        btn_next_element.click()
        return all_attributes(btn_next_element)

    def get_no_data(self):
        xpath = './/div[@class="el-scrollbar__view"]'
        no_data_element = self.new_driver.find_e(By.XPATH, xpath, self.body_wrapper())
        xpath2 = './/span[@class="el-table__empty-text"]'
        text_element = self.new_driver.find_e(By.XPATH, xpath2, no_data_element)
        if text_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 text_element 元素")
        logging.info(f"text_element 属性:{all_attributes(text_element)}")
        return text_element.text

    def count(self):
        pagination = self.pagination()
        style = pagination.get_attribute('style')
        if style == "display: none;":
            number = self.get_no_data()
            print(f'数据总数文本:{number}')
            return int(0)
        xpath = f'.//span[@class="el-pagination__total is-first"]'
        count_element = self.new_driver.find_e(By.XPATH, xpath, self.pagination())
        if count_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 count_element 元素")
        logging.info(f"count_element 属性:{all_attributes(count_element)}")
        text = count_element.text
        match = re.search(r'\d+', text)
        number = match.group()
        return number

    '''
    data_box
    '''

    def table_inner(self):
        xpath = f'.//div[@class="el-table__inner-wrapper"]'
        table_inner_element = self.new_driver.find_e(By.XPATH, xpath, self.data_box())
        if table_inner_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 count_element 元素")
        logging.info(f"table_inner_element 属性:{all_attributes(table_inner_element)}")
        return table_inner_element

    # 列表页字段
    def list_fields(self):
        xpath = './/table[@class="el-table__header"]'
        table_element = self.new_driver.find_e(By.XPATH, xpath, self.table_inner())
        xpath2 = './/div[@class="cell"]'
        field_li_elements = table_element.find_elements(By.XPATH, xpath2)
        if field_li_elements is None:
            logging.warning(f"field_li_elements方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到field_li_elements元素")
        c = [i.text for i in field_li_elements if i.text]
        return c

    def body_wrapper(self):
        xpath = f'.//div[@class="el-table__body-wrapper"]'
        body_wrapper_element = self.new_driver.find_e(By.XPATH, xpath, self.table_inner())
        if body_wrapper_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 body_wrapper_element 元素")
        logging.info(f"body_wrapper_element 属性:{all_attributes(body_wrapper_element)}")
        return body_wrapper_element

    '''
    detailed_box
    '''

    # 所有的子表标签
    def tabs_button(self):
        xpath = f'.//div[@class="el-tabs__header is-top"]'
        tabs_button_element = self.new_driver.find_e(By.XPATH, xpath, self.detailed_box())
        if tabs_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tabs_button_element 元素")
        logging.info(f"tabs_button_element 属性:{all_attributes(tabs_button_element)}")
        return tabs_button_element

    # 子表文本内容
    def tabs_content(self):
        xpath = f'.//div[@class="el-tabs__content"]'
        tabs_content_element = self.new_driver.find_e(By.XPATH, xpath, self.detailed_box())
        if tabs_content_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tabs_content_element 元素")
        logging.info(f"tabs_content_element 属性:{all_attributes(tabs_content_element)}")
        return tabs_content_element

    # 点击子表标签页
    def tab_button(self, tab_name):
        xpath = f'.//div[contains(@class, "el-tabs__item") and text()="{tab_name}"]'
        tabs_content_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_button())
        if tabs_content_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tabs_content_element 元素")
        logging.info(f"tabs_content_element 属性:{all_attributes(tabs_content_element)}")
        tabs_content_element.click()

    # 所有的子表（当前显示的子表：aria-hidden="false"）
    # 如果是编辑页下面是：from class="el-form el-form--small el-form--label-right"
    # 如果是列表页：下面是：div class="app-container"
    # def tab_pane(self):
    #     xpath = f'.//div[@class="el-tab-pane" and @aria-hidden="false"]'
    #     tab_pane_element = self.new_driver.find_e(By.XPATH, xpath, self.tabs_content())
    #     if tab_pane_element is None:
    #         logging.warning(f"未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 tab_pane_element 元素")
    #     logging.info(f"tab_pane_element 属性:{all_attributes(tab_pane_element)}")
    #     return tab_pane_element

    # #获取列表页数据
    # def get_list_data(self, choose_list=None):
    #     xpath = './/div[@class="el-scrollbar__view"]'
    #     choose_data_element = self.new_driver.find_e(By.XPATH, xpath, self.body_wrapper())
    #     c3 = choose_data_element.get_attribute('class')
    #     logging.info(f'当前页面的class= {c3}')
    #     element_html = choose_data_element.get_attribute('innerHTML')
    #     # 通过BeautifulSoup解析HTML
    #     soup = BeautifulSoup(element_html, 'lxml')
    #     table = soup.find('table')
    #     trs = table.select('tr.el-table__row')
    #     data = []
    #     for tr in trs:  # 遍历每一行
    #         tds = tr.find_all('td')
    #         filtered_tds = tds[1:-1]
    #         # 遍历每一列获取文本,strip=True  意思是空的数据不会乱码显示
    #         td_list = [format_output(td.get_text(strip=True)) for td in filtered_tds]
    #         data.append(td_list)
    #     if not choose_list:
    #         return data
    #     else:
    #         b = [b[choose_list + 1] for b in data]
    #         # 格式化输出b，数字，浮点数转化为对应的格式
    #         format_b = [format_output(s) for s in b]
    #         return format_b
    #
