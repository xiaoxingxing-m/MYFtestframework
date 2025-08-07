import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


class InputBox:
    def __init__(self, webdriver, start=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.start = start
        # 获取所有输入框的字段属性id

    def all_input_box_properties(self, ):
        xpath = './/li[@class="field-li" and not(contains(@style,"display: none;"))]'
        items = self.start.find_elements(By.XPATH, xpath)
        dict1 = {}
        for i in items:
            xpath = './/label[contains(@class,"field-label")]'
            label_text_element = self.new_driver.find_e(By.XPATH, xpath, i)

            # print(label_text_element.text)
            xpath2 = './/span[@id]'
            element2 = self.new_driver.find_e(By.XPATH, xpath2, i)
            if not element2:
                xpath3 = './/div[@id]'
                element3 = self.new_driver.find_e(By.XPATH, xpath3, i)
                a = all_attributes(element3)['id']
                # print(all_attributes(element3)['id'])
            else:
                # print(all_attributes(element2)['id'])
                a = all_attributes(element2)['id']
            dict1[label_text_element.text] = {'ID': a}
        return dict1

    # 获取这个输入框的属性
    def input_box_properties(self, field_id):
        xpath = f'.//span[@id="{field_id}"]'
        input_box_properties_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if input_box_properties_element is None:
            logging.warning(f"textbox_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"input_box_properties_element 属性: {all_attributes(input_box_properties_element)}")
        return all_attributes(input_box_properties_element)

    def is_popup(self, field_id):
        xpath = f'.//span[@id="{field_id}"]/span[contains(@class,"mini-buttonedit-border")]'
        is_popup_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if is_popup_element is None:
            logging.warning(f"textbox_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"is_popup_element 属性: {all_attributes(is_popup_element)}")
        return all_attributes(is_popup_element)


    # 获取输入框的值
    def get_input_text(self, field_id):
        xpath = f'.//span[@id="{field_id}"]'
        label_text_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if label_text_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 text_input_element 元素")
        logging.info(f"text_input_element 属性:{all_attributes(label_text_element)}")
        js_script = "return arguments[0].innerText;"
        text = self.webdriver.execute_script(js_script, label_text_element)
        return text

    # 获取textarea的值
    def get_textarea_text(self, field_id):
        xpath = f'.//span[@id="{field_id}"]//span//textarea'
        label_text_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if label_text_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 text_input_element 元素")
        logging.info(f"text_input_element 属性:{all_attributes(label_text_element)}")
        js_script = "return arguments[0].value;"
        text = self.webdriver.execute_script(js_script, label_text_element)
        return text

    # 点击页面的弹出框/下拉按钮
    def input_box_button(self, field_id):
        xpath = f'.//span[@id="{field_id}"]//span[@class="mini-buttonedit-button mini-buttonedit-trigger" ]'
        input_box_button_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if input_box_button_element is None:
            logging.warning(f"input_box_button_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"list_button_element属性：{input_box_button_element.get_attribute('class')}")
        input_box_button_element.click()

    # 文本输入框元素
    def input_box(self, field_id):
        xpath = f'.//span[@id="{field_id}"]//input[@id="{field_id}$text"]'
        logging.info(f"xpath={xpath}")
        # print("xpath=", xpath)
        textbox_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if textbox_element is None:
            logging.warning(f"input_box方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"input_box属性：{textbox_element.get_attribute('class')}")
        return textbox_element

    # 大文本输入框元素
    def textarea_box(self, field_id):
        xpath = f'.//span[@id="{field_id}"]//textarea[@id="{field_id}$text"]'
        logging.info(f"xpath={xpath}")
        # print("xpath=", xpath)
        textarea_element = self.new_driver.find_e(By.XPATH, xpath, self.start)
        if textarea_element is None:
            logging.warning(f"textbox_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 textarea_element 元素")
        logging.info(f"textarea_element：{textarea_element.get_attribute('class')}")
        return textarea_element
