import logging
import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes
from log.Log_Configuration import configure_logging

configure_logging()


class EditForm:

    def __init__(self, webdriver, start_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.start_element = start_element

    def el_form(self):
        xpath = './/form[contains(@class,"el-form") and contains(@class,"el-form--label-right")]'
        el_form_element = self.new_driver.find_e(By.XPATH, xpath, self.start_element)
        if el_form_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 el_form_element 元素")
        logging.info(f"el_form_element 属性:{all_attributes(el_form_element)}")
        return el_form_element

    def el_list(self):
        xpath = './/div[@class="el-divider el-divider--horizontal" and @role="separator"]/following-sibling::div'
        el_list_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if el_list_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 el_list_element 元素")
        logging.info(f"el_list_element 属性:{all_attributes(el_list_element)}")
        return el_list_element

    def edit_buttons(self):
        xpath = './/div[@class="el-form-item el-form-item--default asterisk-left el-form-item--label-right"]'
        edit_buttons = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if edit_buttons is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_buttons 元素")
        logging.info(f"edit_buttons 属性:{all_attributes(edit_buttons)}")
        return edit_buttons

    #编辑页按钮
    def edit_button(self, button_name):
        # xpath = f'.//span[normalize-space()="{button_name}"]'
        xpath =f'.//span[translate(normalize-space(), " ", "") = "{button_name}"]'
        edit_button_element = self.new_driver.find_e(By.XPATH, xpath, self.edit_buttons())
        if edit_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_button_element 元素")
        logging.info(f"edit_button_element 属性:{all_attributes(edit_button_element)}")
        edit_button_element.click()

    # 编辑页的所有字段
    def edit_fields(self):
        xpath = './/label'
        el_form = self.el_form()
        edit_fields_elements = el_form.find_elements(By.XPATH, xpath)
        if edit_fields_elements is None:
            logging.warning(f"edit_fields_elements方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到edit_fields_elements元素")
        # logging.info(f"list_button_element属性：{field_li_elements.get_attribute('class')}")
        c = [i.text for i in edit_fields_elements if i.text]
        return c

    def text_textarea(self,field_name):
        xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]//div[@class]'
        text_textarea_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if text_textarea_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 text_textarea_element 元素")
        logging.info(f"text_textarea_element 属性:{all_attributes(text_textarea_element)}")
        return text_textarea_element


    # 文本输入
    def text_input(self, field_name, field_value):
        xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]//input'
        text_input_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if text_input_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 text_input_element 元素")
        logging.info(f"text_input_element 属性:{all_attributes(text_input_element)}")
        text_input_element.send_keys(field_value)

    # 备注 大文本输入
    def textarea_input(self, field_name, field_value):
        xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]//textarea'
        textarea_input_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if textarea_input_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 textarea_input_element 元素")
        logging.info(f"textarea_input_element 属性:{all_attributes(textarea_input_element)}")
        textarea_input_element.send_keys(field_value)

    # 时间范围输入
    def group_input(self, field_name, input_dict):
        xpath = f'.//div[@class="el-form-item__label" and text()="{field_name}"]'
        group_input_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if group_input_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}")
        logging.info(f"成功获取到 group_input_element 元素")
        logging.info(f"group_input_element 属性:{all_attributes(group_input_element)}")

        for i, j in input_dict.items():
            xpath1 = f'./following-sibling::div[@class="el-form-item__content"]//input[@placeholder="{i}"]'
            # group_input_element.find_element(By.XPATH, xpath1)
            input_element = self.new_driver.find_e(By.XPATH, xpath1, group_input_element)
            input_element.send_keys(j)
        # xpath2 = f'./following-sibling::div[@class="el-form-item__content"]//input[@class="el-input__inner" and @placeholder="最小值"]'
        # input_element = self.new_driver.find_e(By.XPATH, xpath2,group_input_element)
        # input_element.send_keys("2")

    # 下拉框按钮
    def combobox_button(self, field_name):
        xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]//div[@class="el-select__suffix"]/i'
        edit_button_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if edit_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_button_element 元素")
        logging.info(f"edit_button_element 属性:{all_attributes(edit_button_element)}")
        edit_button_element.click()

    #判断是只读下拉框，还是输入下拉框
    def combobox_attribute(self, field_name):
        xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]//input'
        edit_button_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if edit_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 edit_button_element 元素")
        logging.info(f"edit_button_element 属性:{all_attributes(edit_button_element)}")
        a_dict = all_attributes(edit_button_element)
        # print("所有键（dict_keys）:", a_dict.keys())
        # print("转换为列表:", list(a_dict.keys()))
        if 'readonly' in a_dict:
            print(f'【{field_name}】是只读下拉框')
        else:
            print(f'【{field_name}】是输入下拉框')
        return a_dict

    # 获取必填校验信息
    def get_input_msgs(self):
        time.sleep(0.5)
        xpath = './/div[@class="el-form-item__error"]'
        el_form = self.el_form()
        input_msgs_elements = el_form.find_elements(By.XPATH, xpath)
        if input_msgs_elements is None:
            logging.warning(f"edit_fields_elements方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到input_msgs_elements元素")
        c = [i.text for i in input_msgs_elements if i.text]
        return c

    def get_text(self, field_name):
        xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]//input'
        text_input_element = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
        if text_input_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 text_input_element 元素")
        logging.info(f"text_input_element 属性:{all_attributes(text_input_element)}")
        a_dict = all_attributes(text_input_element)
        if 'readonly' in a_dict:
            xpath = f'.//label[text()="{field_name}"]/following-sibling::div[@class="el-form-item__content"]'
            readonly = self.new_driver.find_e(By.XPATH, xpath, self.el_form())
            js_script = "return arguments[0].innerText;"
            text = self.webdriver.execute_script(js_script, readonly)
            return text
        else:
            js_script = "return arguments[0].value;"
            text = self.webdriver.execute_script(js_script, text_input_element)
            return text
        # 获取普通元素的文本（如 div、span）js_script = "return arguments[0].innerText;"
        # 获取包含隐藏文本的内容 js_script = "return arguments[0].textContent;"
        # 获取 input/textarea 的值：js_script = "return arguments[0].value;"
