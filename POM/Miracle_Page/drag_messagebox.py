#提示信息弹出框，比如要不要删除
#-class = mini-panel mini-window mini-window-drag mini-messagebox  (确认弹出框)
import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


class DragMessageBoxOld:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        # self.start_element = self.new_driver.find_e(By.XPATH,  '//div[@class="mini-panel mini-window mini-window-drag mini-messagebox"]')
        # if not self.start_element:
        #     logging.error("无法找到消息框元素") mini-panel mini-window mini-window-drag mini-messagebox

    def message_box(self):
        xpath = '//div[@class="mini-panel mini-window mini-window-drag mini-messagebox"]'
        message_box_element = self.new_driver.find_e(By.XPATH, xpath)
        if message_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到message_box_element元素")
        logging.info(f"message_box_element 属性: {all_attributes(message_box_element)}")
        return message_box_element

    def panel_viewport(self):
        # 下面有body和footer
        xpath = './/div[@class="mini-panel-viewport"]'
        panel_viewport_element = self.new_driver.find_e(By.XPATH, xpath, self.message_box())
        if panel_viewport_element is None:
            logging.warning(f" panel_viewport_element 未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 panel_viewport_element 元素")
        logging.info(f"panel_viewport_element 属性: {all_attributes(panel_viewport_element)}")
        return panel_viewport_element

    def panel_body(self):
        xpath = './/div[@class="mini-panel-body"]'
        panel_body_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_viewport())
        if panel_body_element is None:
            logging.warning(f"panel_body_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到panel_body_element元素")
        logging.info(f"panel_body_element 属性: {all_attributes(panel_body_element)}")
        return panel_body_element



    # 人员管理-修改口令
    def messagebox_content(self):
        xpath = './/div[@class="mini-messagebox-content"]'
        messagebox_content_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_body())
        if messagebox_content_element is None:
            logging.warning(f"messagebox_content未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到messagebox_content元素")
        logging.info(f"messagebox_content_element 属性: {all_attributes(messagebox_content_element)}")
        return messagebox_content_element

    # 人员管理-修改口令
    def messagebox_buttons(self):
        xpath = './/div[@class="mini-messagebox-buttons"]'
        messagebox_buttons_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_body())
        if messagebox_buttons_element is None:
            logging.warning(f"messagebox_buttons_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到messagebox_buttons_element元素")
        logging.info(f"messagebox_buttons_element 属性: {all_attributes(messagebox_buttons_element)}")
        return messagebox_buttons_element

    '''
    上面是元素，下面是操作
    '''
    def get_reminder_msg_pop_optimize(self, button_name=None):
        if not button_name:
            element = self.new_driver.find_e(By.XPATH,
                              './/div[@class="mini-panel-body"]',self.message_box())
            # msg =self.find.find_e(By.XPATH,
            #                   './/div[@class="mini-messagebox-content"]').text
            msg = element.text
            return msg
        else:
            button = self.new_driver.find_e(By.XPATH, f'.//a[@class="mini-button"]/span[text()="{button_name}"]',self.message_box())
            logging.info(f"已查询到【{button_name}】按钮元素")
            logging.info(f"信息提示框的 button 属性: {all_attributes(button)}")
            if button:
                button.click()
            else:
                logging.error(f"当前页面没有【{button_name}】按钮，请确认")
                raise NoSuchElementException(f"🚀🚀元素未找到：{button}.")



    # 人员管理-修改口令
    def msg_button(self, button_name):
        xpath = f'.//span[@class="mini-button-text " and text()="{button_name}"]'
        msg_button_element = self.new_driver.find_e(By.XPATH, xpath, self.messagebox_buttons())
        if msg_button_element is None:
            logging.warning(f"msg_button_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到msg_button_element元素")
        logging.info(f"msg_button_element 属性: {all_attributes(msg_button_element)}")
        msg_button_element.click()

    # 人员管理-修改口令
    def msg_text(self, text):
        xpath = './/input'
        msg_text_element = self.new_driver.find_e(By.XPATH, xpath, self.messagebox_content())
        if msg_text_element is None:
            logging.warning(f"msg_text_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到msg_text_element元素")
        logging.info(f"msg_text_element 属性: {all_attributes(msg_text_element)}")
        msg_text_element.element.send_keys(text)


