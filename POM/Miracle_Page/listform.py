"""
form  id="list-form"
-class="mini-fit"（删除）  class="mini-panel mini-grid mini-datagrid" （id="datagrid"）
    class="mini-layout-2" and @id="list-layout"（删除）class="mini-panel-border mini-grid-border"
        class="mini-panel-viewport mini-grid-viewport"
            class="mini-panel-toolbar"
                #按钮栏：class="mini-toolbar" and @id="list-toolbar"
                    id="toolbar-items"
                    class="mini-pager"
                        class="mini-pager-left"
                        class="mini-pager-right"
                # 列表名：class="mini-grid-columns"
                # 查询框：class="mini-grid-filterRow"
                # 数据：class="mini-panel-body mini-grid-rows"
    以下内容无
    class="mini-layout-2" and @id="edit-layout" （无）
        -class="mini-tabs mini-tabs-2 mini-tabs-position-top"  id="edit-tabs" （有右侧子表）
        -class="mini-tabs-2"                                   id="edit-tabs"    无右侧子表
"""
import logging
import time
from bs4 import BeautifulSoup
from selenium.common import NoSuchElementException

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.iframe import IframeNew

from commons.decorator import time_decorator
from commons.utils import format_output, all_attributes
from log.Log_Configuration import configure_logging
from selenium.webdriver.common.by import By

configure_logging()
'''
list【1】：  
1.form id="list-form" 
2.class="mini-fit" 
3.class="mini-layout-2"and id="list-layout" 
4.region="center" 
5.class="mini-panel mini-grid mini-datagrid"  id="datagrid" 
6.class="mini-panel-border mini-grid-border"
list【2】：  
1.id="list-form"----
2.class="mini-panel mini-grid mini-datagrid autoheight"  id="datagrid"
3.class="mini-panel-border mini-grid-border"
'''


class ListFormNew:

    def __init__(self, webdriver, parent_element=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.parent_element = parent_element

    def datagrid(self):
        xpath = './/div[contains(@class, "mini-panel")]'
        datagrid_element = self.new_driver.find_e(By.XPATH, xpath, self.parent_element)
        if datagrid_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 datagrid_element 元素")
        logging.info(f"datagrid_element 属性: {all_attributes(datagrid_element)}")
        return datagrid_element

    def grid_border(self):
        xpath = './/div[@class="mini-panel-border mini-grid-border"]'
        grid_border_element = self.new_driver.find_e(By.XPATH, xpath, self.datagrid())
        if grid_border_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 grid_border_element 元素")
        logging.info(f"grid_border_element 属性: {all_attributes(grid_border_element)}")
        return grid_border_element

    def grid_viewport(self):
        xpath = './/div[@class="mini-panel-viewport mini-grid-viewport"]'
        grid_viewport_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_border())
        if grid_viewport_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到grid_viewport元素")
        logging.info(f"grid_viewport_element 属性: {all_attributes(grid_viewport_element)}")
        return grid_viewport_element

    '''
    按钮       class="mini-panel-toolbar"
    按钮       div[@class="mini-toolbar" and @id="list-toolbar"]
    列表名     class="mini-grid-columns"
    查询框     class="mini-grid-filterRow"
    数据       class="mini-panel-body mini-grid-rows"
    '''

    '''
    查询框
    '''

    def filter_row(self):
        xpath = './/div[@class="mini-grid-filterRow"]'
        list_layout_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_viewport())
        if list_layout_element is None:
            logging.warning(f"filter_row方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到filter_row元素")
        logging.info(f"list_layout_element 属性: {all_attributes(list_layout_element)}")
        return list_layout_element

    def filter_row_view(self):
        xpath = './/div[@class="mini-grid-filterRow-view"]'
        filter_row_view_element = self.new_driver.find_e(By.XPATH, xpath, self.filter_row())
        if filter_row_view_element is None:
            logging.warning(f"filter_row方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 filter_row_view_element 元素")
        logging.info(f"filter_row_view_element 属性: {all_attributes(filter_row_view_element)}")
        return filter_row_view_element

    '''
    数据
    '''

    # 数据栏
    def grid_row(self):
        xpath = './/div[@class="mini-panel-body mini-grid-rows"]'
        list_layout_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_viewport())
        if list_layout_element is None:
            logging.warning(f"grid_row方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 menu_element 元素")
        logging.info(f"list_layout_element 属性: {all_attributes(list_layout_element)}")
        return list_layout_element

    # 更加精细的数据栏
    #如果是列表页会有2个div
    # 1.下拉刷新【class="minirefresh-downwrap minirefresh-hardware-speedup status-default"】--class="mini-grid-rows-content"
    # 2.数据【class="minirefresh-scroll minirefresh-hardware-speedup"】--- class="mini-grid-rows-content"
    #如果是下拉框table则为 --- class="mini-grid-rows-content"
    def mini_refresh(self):
        xpath = './/div[contains(@class, "mini-grid-rows-view")]'
        mini_refresh_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_row())
        if mini_refresh_element is None:
            logging.warning(f"mini_refresh_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到mini_refresh_element元素")
        logging.info(f"mini_refresh_element 属性: {all_attributes(mini_refresh_element)}")
        return mini_refresh_element

    # 获取没有更多数据(目前没有用到)
    def upwrap_tips(self):
        xpath = './/p[@class="upwrap-tips"]'
        upwrap_tips_element = self.new_driver.find_e(By.XPATH, xpath, self.mini_refresh())
        if upwrap_tips_element is None:
            logging.warning(f"upwrap_tips_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到upwrap_tips_element元素")
        logging.info(f"upwrap_tips_element 属性: {all_attributes(upwrap_tips_element)}")
        return upwrap_tips_element.text

    def rows_content(self):
        xpath = './/div[@class="mini-grid-rows-content"]'
        rows_content_element = self.new_driver.find_e(By.XPATH, xpath, self.mini_refresh())
        if rows_content_element is None:
            logging.warning(f"rows_content_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到rows_content_element元素")
        logging.info(f"rows_content_element 属性: {all_attributes(rows_content_element)}")
        return rows_content_element

    # 用来执行js拖动页面

    '''
    按钮
    '''

    # 按钮栏
    def panel_toolbar(self):
        xpath = './/div[@class="mini-panel-toolbar"]'
        panel_toolbar_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_viewport())
        if panel_toolbar_element is None:
            logging.warning(f"panel_toolbar方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到panel_toolbar元素")
        logging.info(f"panel_toolbar_element 属性: {all_attributes(panel_toolbar_element)}")
        return panel_toolbar_element

    # 列表页按钮
    def list_toolbar(self):
        xpath = './/div[@class="mini-toolbar" and @id="list-toolbar"]'
        # 这里应该是self.panel_toolbar
        list_toolbar_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_toolbar())
        if list_toolbar_element is None:
            logging.warning(f"list_toolbar方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到list_toolbar_element元素")
        logging.info(f"list_toolbar_element 属性: {all_attributes(list_toolbar_element)}")
        return list_toolbar_element

    # 查询 新增 删除
    def toolbar_button(self):
        xpath = './/span[@id="toolbar-items"]'
        toolbar_button_element = self.new_driver.find_e(By.XPATH, xpath, self.list_toolbar())
        if toolbar_button_element is None:
            logging.warning(f"toolbar_button方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到toolbar_button_element元素")
        logging.info(f"toolbar_button_element 属性: {all_attributes(toolbar_button_element)}")
        return toolbar_button_element

    # 上传数据按钮
    def upload_files(self, file_path):
        xpath = './/input[@id="select-file"]'
        upload_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_button())
        if upload_element is None:
            logging.warning(f"upload_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到upload_element元素")
        logging.info(f"upload_element 属性: {all_attributes(upload_element)}")
        upload_element.send_keys(file_path)

    # 右侧count、下载
    def toolbar_pager(self):
        xpath = './/div[@class="mini-pager" and @id="toolbar-pager"]'
        toolbar_pager_element = self.new_driver.find_e(By.XPATH, xpath, self.list_toolbar())
        if toolbar_pager_element is None:
            logging.warning(f"toolbar_pager方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 toolbar_pager_element 元素")
        logging.info(f"toolbar_pager_element 属性: {all_attributes(toolbar_pager_element)}")
        return toolbar_pager_element

    # 翻页 下载
    def toolbar_pager_lift(self):
        xpath = './/div[@class="mini-pager-left"]'
        # 这里应该是self.toolbar_pager
        toolbar_pager_lift_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_pager())
        if toolbar_pager_lift_element is None:
            logging.warning(f"toolbar_pager_lift_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 toolbar_pager_lift_element 元素")
        logging.info(f"toolbar_pager_lift_element 属性: {all_attributes(toolbar_pager_lift_element)}")
        return toolbar_pager_lift_element

    # 数据总数
    def toolbar_pager_right(self):
        xpath = './/div[@class="mini-pager-right"]'
        # 这里应该是self.toolbar_pager
        toolbar_pager_right_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_pager())
        if toolbar_pager_right_element is None:
            logging.warning(f"toolbar_pager_right_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 toolbar_pager_right_element 元素")
        logging.info(f"toolbar_pager_right_element 属性: {all_attributes(toolbar_pager_right_element)}")
        return toolbar_pager_right_element
        # return int(toolbar_pager_element.text[:-1])

    '''
    上面是元素，下面是操作
    '''

    # # 列表页按钮
    # def list_button(self, module_name):
    #     xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text() = "{module_name}"]'
    #     list_button_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_button())
    #     if list_button_element is None:
    #         logging.warning(f"list_button方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 list_button_element 元素")
    #     logging.info(f"list_button_element 属性: {all_attributes(list_button_element)}")
    #     list_button_element.click()
    #
    # # 针对图片+文字按钮 没有文字的
    # def list_button_new(self, module_name, pic=False):
    #     if not pic:
    #         xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text() = "{module_name}"]'
    #         list_button_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_button())
    #         if list_button_element is None:
    #             logging.warning(f"list_button方法未能找到元素: {xpath}")
    #             raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #         logging.info(f"成功获取到 list_button_element 元素")
    #         logging.info(f"list_button_element 属性: {all_attributes(list_button_element)}")
    #         list_button_element.click()
    #     else:
    #         xpath = f'.//a[@title="{module_name}"]'
    #         list_button_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_button())
    #         logging.info(f"成功获取到 list_button_element 元素")
    #         logging.info(f"list_button_element 属性: {all_attributes(list_button_element)}")
    #         list_button_element.click()
    #
    # def list_button_text(self):
    #     xpath = './/a[contains(@class, "mini-button")]'
    #     list_button_text_element = self.toolbar_button().find_elements(By.XPATH, xpath)
    #     a = []
    #     for i in list_button_text_element:
    #         title = i.get_attribute("title")
    #         text = i.text
    #         # print(f'title = {title}')
    #         # print(f'text = {text}')
    #         # print('*'*100)
    #         if text and text != ' ':
    #             a.append(text)
    #         elif title:
    #             a.append(title)
    #         # if title:  # 如果有 title 属性，则添加
    #         #     a.append(title)
    #         # elif text:  # 如果 title 为空但 text 不为空，则添加 text
    #         #     a.append(text)
    #     return a

    # 显示数据总数
    def data_count(self):
        count = self.toolbar_pager_right().text[:-1]
        return int(count)

    # 重置查询
    def reset_query(self):
        xpath = './/span[@class="mini-button-text  mini-button-icon-text " and text() = "查询"]/following-sibling::span[1]'
        reset_query_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_button())
        if reset_query_element is None:
            logging.warning(f"list_button方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 reset_query_element 元素")
        logging.info(f"reset_query_element 属性: {all_attributes(reset_query_element)}")

        reset_query_element.click()
        reset_2 = './/div[@id="el_reset"]/div'
        iframe = IframeNew(self.webdriver)
        reset_2_button = self.new_driver.find_e(By.XPATH, reset_2, iframe.menu_float())
        if reset_2_button is None:
            logging.warning(f"list_button方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 reset_2_button 元素")
        logging.info(f"reset_2_button 属性: {all_attributes(reset_2_button)}")
        reset_2_button.click()

    # 加载数据
    @time_decorator
    def load_data(self):
        count = self.data_count()
        # print("数据总数为：", count)
        if int(count) > 100:
            xpath = './/span[@class="mini-buttonedit-button mini-buttonedit-trigger"]'
            button_element = self.new_driver.find_e(By.XPATH, xpath, self.toolbar_pager())
            if button_element is None:
                logging.warning(f"button_element方法未能找到元素: {xpath}")
                raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")

            logging.info(f"成功获取到button_element元素")
            logging.info(f"button_element属性：{button_element.get_attribute('class')}")
            button_element.click()
            time.sleep(0.5)
            xpath = ".//table[@class='mini-listbox-items']//td[text()='100']"
            iframe = IframeNew(self.webdriver)
            button_element = self.new_driver.find_e(By.XPATH, xpath, iframe.mini_popup())
            if button_element is None:
                logging.warning(f"button_element方法未能找到元素: {xpath}")
                raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
            logging.info(f"成功获取到button_element元素")
            logging.info(f"button_element属性：{button_element.get_attribute('class')}")
            button_element.click()
            time.sleep(1)
        while True:
            xpath = './/*[@id="minirefresh"]/div[2]/div[2]/p[2]'
            target_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_row())
            # 使用 JavaScript 滚动到目标元素
            self.webdriver.execute_script(
                "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
                target_element)
            # 直到文本的内容为"没有更多数据"，停止循环
            if target_element.text == "没有更多数据":
                break

    @time_decorator
    # 如果是选择数据choose_list=3
    def get_list_data(self, choose_list=None):
        # xpath = './/div[@class="mini-panel-body mini-grid-rows"]'
        xpath = './/div[2]//div[@class="mini-grid-rows-content"]'
        choose_data_element = self.new_driver.find_e(By.XPATH, xpath, self.grid_row())
        # 查询他父亲 其实就是找到:class="mini-grid-rows-view"或者 class="minirefresh-scroll minirefresh-hardware-speedup"
        c = choose_data_element.find_element(By.XPATH, 'parent::div')
        # c3 是调试用的
        c3 = c.get_attribute('class')
        logging.info(f'当前页面的class= {c3}')
        element_html = c.get_attribute('innerHTML')
        # 通过BeautifulSoup解析HTML
        soup = BeautifulSoup(element_html, 'lxml')
        table = soup.find('table')
        trs = table.select('tr.mini-grid-row')
        data = []
        for tr in trs:  # 遍历每一行
            tds = tr.find_all('td', id=True)
            # 遍历每一列获取文本,strip=True  意思是空的数据不会乱码显示
            td_list = [format_output(td.get_text(strip=True)) for td in tds]
            data.append(td_list)
        if not choose_list:
            return data
        else:
            b = [b[choose_list + 1] for b in data]
            # 格式化输出b，数字，浮点数转化为对应的格式
            format_b = [format_output(s) for s in b]
            return format_b
