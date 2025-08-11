import logging
from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from POM.Base.Base_find_element import Find
from commons.decorator import time_decorator
from commons.utils import all_attributes
from log.Log_Configuration import configure_logging

# 调用日志配置函数
configure_logging()

"""
form id="list-form"  method="post"
 -iframe
    -form id="list-form"（列表页）
    -class="mini-toolbar" id="edit-toolbar"   （编辑页按钮）
    -class="mini-fit"     （编辑页）
    -class="mini_menu"    （重置按钮专用）
    -class="mini_popup"   （下拉框数据）

"""


class IframeNew:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def edit_toolbar(self):
        xpath = '//div[@class="mini-toolbar"]'
        edit_toolbar_element = self.new_driver.find_e(By.XPATH, xpath)
        if edit_toolbar_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到edit_toolbar_element元素")
        logging.info(f"edit_toolbar_element属性：{edit_toolbar_element.get_attribute('class')}")
        logging.info(f"edit_toolbar_element属性：{edit_toolbar_element.get_attribute('id')}")
        return edit_toolbar_element

    def mini_fit(self):
        xpath = '//div[@class="mini-fit"]'
        mini_fit_element = self.new_driver.find_e(By.XPATH, xpath)
        if mini_fit_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到mini_fit_element元素")
        logging.info(f"mini_fit_element属性：{mini_fit_element.get_attribute('class')}")
        return mini_fit_element

    '''
    mini_menu
    '''

    def mini_menu(self):
        # xpath = '//div[@class="mini-menu mini-menu-open" and @id="mm-query" and not(contains(@style, "display: none"))]'
        # id 可能是其他情况
        xpath = '//div[@class="mini-menu mini-menu-open" and not(contains(@style, "display: none"))]'
        mini_menu_element = self.new_driver.find_e(By.XPATH, xpath)
        if mini_menu_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到mini_menu_element元素")
        logging.info(f"mini_menu_element:class属性：{mini_menu_element.get_attribute('class')}")
        logging.info(f"mini_menu_element:id属性：{mini_menu_element.get_attribute('id')}")
        return mini_menu_element

    def menu_inner(self):
        xpath = './/div[@class="mini-menu-border"]//div[@class="mini-menu-inner"]'
        menu_inner_element = self.new_driver.find_e(By.XPATH, xpath, self.mini_menu())
        if menu_inner_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到menu_inner_element元素")
        logging.info(f"menu_inner_element:class属性：{menu_inner_element.get_attribute('class')}")
        return menu_inner_element

    def menu_float(self):
        xpath = './/div[@class="mini-menu-float"]'
        menu_float_element = self.new_driver.find_e(By.XPATH, xpath, self.mini_menu())
        if menu_float_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到menu_inner_element元素")
        logging.info(f"menu_float_element:class属性：{menu_float_element.get_attribute('class')}")
        return menu_float_element

    # 提交工作流流程（重置按钮，提交工作流按钮）
    def menu_button(self, but_name):
        xpath = f'.//div[@class="mini-menuitem"]//div[@class="mini-menuitem-text" and text()="{but_name}"]'
        menu_button_element = self.new_driver.find_e(By.XPATH, xpath, self.menu_float())
        if menu_button_element is None:
            logging.warning(f"menu_button方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 menu_element 元素")
        logging.info(f"menu_button_element属性：{menu_button_element.get_attribute('class')}")
        logging.info(f"menu_button_element属性：{menu_button_element.get_attribute('id')}")
        return menu_button_element

    '''
    mini_popup
    '''

    # mini_popup下面有，但是目前没有用到
    # class="mini-listbox-items"
    # class="mini-grid-table"
    def mini_popup(self):
        xpath = '//div[@class="mini-popup" and not(contains(@style, "display: none"))]'
        mini_popup_element = self.new_driver.find_e(By.XPATH, xpath)
        if mini_popup_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到mini_popup_element元素")
        logging.info(f"mini_popup_element属性：{all_attributes(mini_popup_element)}")
        return mini_popup_element

    def mini_popup2(self):
        xpath = '//div[@class="mini-popup" and not(contains(@style, "display: none"))]'
        try:
            mini_shadow_elements = WebDriverWait(self.webdriver, 2).until(
                EC.presence_of_all_elements_located((By.XPATH, xpath))
            )
            if not mini_shadow_elements:
                logging.warning(f"未能找到元素: {xpath}")
                return False
            logging.info(f"成功获取到mini_popup_element元素")
            return mini_shadow_elements[0]
        except TimeoutException:
            logging.warning(f"等待元素超时: {xpath}")
            return False

    '''
    其他
    '''

    def list_form(self):
        xpath = '//form[@id="list-form"]'
        list_form_element = self.new_driver.find_e(By.XPATH, xpath)
        if list_form_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到list_form_element元素")
        logging.info(f"list_form_element属性：{list_form_element.get_attribute('id')}")
        logging.info(f"list_form_element属性：{list_form_element.get_attribute('method')}")
        return list_form_element

    # 修改口令弹出框（可以单写一个class）
    def table_editform(self):
        xpath = '//table[@id="edit-form"]'
        table_editform_element = self.new_driver.find_e(By.XPATH, xpath)
        if table_editform_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到table_editform_element元素")
        logging.info(f"table_editform_element属性 id：{table_editform_element.get_attribute('id')}")
        logging.info(f"table_editform_element属性 style：{table_editform_element.get_attribute('style')}")
        return table_editform_element

    def div_editform(self):
        xpath = '//div[align="middle" and id="editform"]'
        div_editform_element = self.new_driver.find_e(By.XPATH, xpath)
        if div_editform_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到div_editform_element元素")
        logging.info(f"div_editform_element属性 id：{div_editform_element.get_attribute('id')}")
        logging.info(f"div_editform_element属性 class：{div_editform_element.get_attribute('class')}")
        return div_editform_element

    '''

    '''

    # @time_decorator
    # def edit_button_class(self, button_name):
    #     # xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text() = "{button_name}"]'
    #     xpath = f'.//span[contains(@class,"mini-button-text") and text() = "{button_name}"]'
    #     edit_button_element = self.new_driver.find_e(By.XPATH, xpath, self.edit_toolbar())
    #     if edit_button_element is None:
    #         logging.warning(f"edit_button方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 menu_element 元素")
    #     logging.info(f"edit_button_element属性：{edit_button_element.get_attribute('class')}")
    #     logging.info(f"edit_button_element属性：{edit_button_element.get_attribute('id')}")
    #     edit_button_element.click()

    # @time_decorator
    # def edit_button_text(self):
    #     xpath = './/a'
    #     # list_button_text_element = self.new_driver.find_e(By.XPATH, xpath, self.edit_toolbar())
    #     list_button_text_element = self.edit_toolbar().find_elements(By.XPATH, xpath)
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

    # def mini_popups(self): #可以舍弃了，使用mini_shadow进行判断
    #     xpath = '//div[@class="mini-popup" and not(contains(@style, "display: none"))]'
    #     mini_popup_elements = self.webdriver.find_elements(By.XPATH, xpath)
    #     if not mini_popup_elements:
    #         logging.warning(f"未能找到元素: {xpath}")
    #         return int(0)
    #     logging.info(f"成功获取到mini_popup_elements元素")
    #     logging.info(f"mini_popup_elements属性：{all_attributes(mini_popup_elements)}")
    #     return len(mini_popup_elements)

    # def mini_shadow(self):
    #     xpath = '//div[@class="mini-shadow"]'
    #     try:
    #         # 直接使用等待返回的元素列表
    #         mini_shadow_elements = WebDriverWait(self.webdriver, 2).until(
    #             EC.presence_of_all_elements_located((By.XPATH, xpath))
    #         )
    #         return len(mini_shadow_elements)
    #     except TimeoutException:
    #         logging.warning(f"等待元素超时: {xpath}")
    #         return 0
    # def mini_shadow1(self, require_elements=False):
    #     xpath = '//div[@class="mini-shadow"]'
    #     if require_elements:
    #         mini_shadow_elements = WebDriverWait(self.webdriver, 1).until(
    #             EC.presence_of_all_elements_located((By.XPATH, xpath))
    #         )
    #         print('长度：',len(mini_shadow_elements))
    #         return len(mini_shadow_elements)
    #     # `presence_of_all_elements_located`
    #     # 它表示等待页面上至少有一个符合定位器（locator）的元素出现。注意：它要求至少存在一个元素，但可以存在多个。
    #     try:
    #         self.webdriver.find_elements(By.XPATH, xpath)
    #     except TimeoutException:
    #         return 0

    # 用来判断是否有下来框，没有的话就是下拉弹出框
    # def mini_popup2(self):
    #     xpath = '//div[@class="mini-popup" and not(contains(@style, "display: none"))]'
    #     mini_popup_element = self.webdriver.find_elements(By.XPATH, xpath)
    #     a = len(mini_popup_element)
    #     # print(a)
    #     if not a :
    #         logging.warning(f"未能找到元素: {xpath}")
    #         return False
    #         # raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到mini_popup_element元素")
    #     # logging.info(f"mini_popup_element属性：{all_attributes(mini_popup_element)}")
    #     return mini_popup_element[0]
    #
    # def mini_popup2(self):
    #     xpath = '//div[@class="mini-popup" and not(contains(@style, "display: none"))]'
    #     mini_shadow_elements = WebDriverWait(self.webdriver, 2).until(
    #                     EC.presence_of_all_elements_located((By.XPATH, xpath))
    #                 )
    #     # a = len(mini_shadow_elements)
    #     if not mini_shadow_elements :
    #         logging.warning(f"未能找到元素: {xpath}")
    #         return False
    #         # raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到mini_popup_element元素")
    #     # logging.info(f"mini_popup_element属性：{all_attributes(mini_shadow_elements)}")
    #     return mini_shadow_elements[0]
