import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


# 弹出框
class PopUp:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def popup_box(self):
        xpath = '//div[@class="el-overlay" and not(contains(@style, "display: none"))]'
        popup_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if popup_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 popup_box_element 元素")
        logging.info(f"新增弹出框页面popup_box_element 属性:{all_attributes(popup_box_element)}")
        return popup_box_element

    def popup_msg_box(self):
        xpath = '//div[@class="el-overlay is-message-box" and not(contains(@style, "display: none"))]'
        popup_msg_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if popup_msg_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 popup_msg_box_element 元素")
        logging.info(f"弹出提示框 popup_msg_box_element 属性:{all_attributes(popup_msg_box_element)}")
        return popup_msg_box_element

    def dialog(self):
        xpath = './/div[@role="dialog" and @class="el-overlay-dialog"]'
        dialog_element = self.new_driver.find_e(By.XPATH, xpath,self.popup_box())
        if dialog_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 dialog_element 元素")
        logging.info(f"弹出提示框 dialog_element 属性:{all_attributes(dialog_element)}")
        return dialog_element

    def el_dialog(self):
        xpath = './/div[@class="el-dialog is-align-center"]'
        el_dialog_element = self.new_driver.find_e(By.XPATH, xpath,self.dialog())
        if el_dialog_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 el_dialog_element 元素")
        logging.info(f"弹出提示框 el_dialog_element 属性:{all_attributes(el_dialog_element)}")
        return el_dialog_element

    '''
    header
    '''
    def header(self):
        xpath = './/div[@class="el-overlay" and not(contains(@style, "display: none"))]'
        header_element = self.new_driver.find_e(By.XPATH, xpath,self.el_dialog())
        if header_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 header_element 元素")
        logging.info(f"header_element 属性:{all_attributes(header_element)}")
        return header_element

    #获取弹出框名称
    def popup_name(self):
        xpath = './/span[@role="heading" and @class="el-dialog__title"]'
        popup_name_element = self.new_driver.find_e(By.XPATH, xpath,self.el_dialog())
        if popup_name_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 popup_box_element 元素")
        logging.info(f"popup_name_element 属性:{all_attributes(popup_name_element)}")
        return popup_name_element.text

    def popup_close(self):
        xpath = './/button[@aria-label="关闭此对话框" and @class="el-dialog__headerbtn"]//i[@class="el-icon el-dialog__close"]'
        popup_close_element = self.new_driver.find_e(By.XPATH, xpath, self.el_dialog())
        if popup_close_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 popup_close_element 元素")
        logging.info(f"popup_close_element 属性:{all_attributes(popup_close_element)}")
        return popup_close_element.text


    def dialog_body(self):
        xpath = './/div[@class="el-dialog__body"]'
        dialog_body_element = self.new_driver.find_e(By.XPATH, xpath,self.el_dialog())
        if dialog_body_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 dialog_body_element 元素")
        logging.info(f"dialog_body_element 属性:{all_attributes(dialog_body_element)}")
        return dialog_body_element

    def footer_buttons(self):
        xpath = './/footer[@class="el-dialog__footer"]'
        footer_buttons_element = self.new_driver.find_e(By.XPATH, xpath, self.popup_box())
        if footer_buttons_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 footer_buttons_element 元素")
        logging.info(f"footer_buttons_element 属性:{all_attributes(footer_buttons_element)}")
        # print(f"footer_buttons_element 属性:{all_attributes(footer_buttons_element)}")
        return footer_buttons_element

    def footer_button(self, button_name):
        # xpath = f'.//span[text()="{button_name}"]'
        xpath = f'.//span[translate(normalize-space(), " ", "") = "{button_name}"]'
        footer_button_element = self.new_driver.find_e(By.XPATH, xpath, self.footer_buttons())
        if footer_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 footer_button_element 元素")
        logging.info(f"footer_button_element 属性:{all_attributes(footer_button_element)}")
        footer_button_element.click()

    # 获取提示框信息
    def get_prompt_msg(self):
        xpath = './/div[@class="el-message-box__content"]//div[@class="el-message-box__message"]//p'
        get_prompt_msg_element = self.new_driver.find_e(By.XPATH, xpath, self.popup_msg_box())
        if get_prompt_msg_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 get_prompt_msg_element 元素")
        logging.info(f"弹出提示框 get_prompt_msg_element 属性:{all_attributes(get_prompt_msg_element)}")
        return get_prompt_msg_element.text

    # 提示框按钮
    def get_prompt_button(self, button_name):
        xpath = f'.//div[@class="el-message-box__btns"]//span[text()="{button_name}"]'
        get_prompt_button_element = self.new_driver.find_e(By.XPATH, xpath, self.popup_msg_box())
        if get_prompt_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 get_prompt_button_element 元素")
        logging.info(f"弹出提示框 get_prompt_button_element 属性:{all_attributes(get_prompt_button_element)}")
        get_prompt_button_element.click()
