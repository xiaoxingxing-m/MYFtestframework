import logging
import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


# class="mini-panel mini-window mini-window-drag"  id="groupNamepopwin"                 人员弹框[i]
# class="mini-panel mini-window mini-window-drag"  id="edit-dialog-puXvloqhnRqLuyXJ"    新增弹框[i]
# class="mini-panel mini-window"                   id="edit-dialog-puXvloqhnRqLuyXJ"    新增弹框 无法拖拽(全屏) [i]
# class="mini-panel mini-window mini-window-drag"  id="win-addAssertation"    批量添加设备弹出框[i]

# class="mini-panel mini-window mini-window-drag"  id="win-changeStatusBatch" 状态变更 [i]
# class="mini-panel mini-window mini-window-drag"  id="mini-14"               开发平台/技术支持[i]
# class="mini-panel mini-window mini-window-drag"  id="win-upward-tab"          修改口令
# class="mini-panel mini-window mini-window-drag"  id="divSetCheckPeriod"     批量设置探伤周期
# class="mini-panel mini-window mini-window-drag"  id="mini-35"               提交工作流输入意见

class DragWindowNew:
    """
    panel:面板  viewport:视图
    mini-panel mini-window mini-window-drag
    -class="mini-panel-viewport"                                           viewport_class()
        -class="mini-panel-body"                                           panel_body_class(self)
            -iframe                                                        pop_frame()
                -form id="list-form"                                       无
        -class="mini-panel-footer"                                         footer_class()

    #需要一个父元素（批量设置探伤周期，iframe弹出框中有个DragWindow）
    """

    def __init__(self, webdriver, field_name, pop_name=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        time.sleep(0.2)
        if field_name == "pop":
            self.start_element = f"(//*[contains(@class, 'mini-modal') and contains(@style, 'display: block')])[last()]/preceding-sibling::div[@id='{pop_name}popwin']"
        elif field_name == "edit":
            self.start_element = "((//*[contains(@class, 'mini-modal') and contains(@style, 'display: block')])/preceding-sibling::div[starts-with(@id, 'edit-dialog')])[last()]"
        elif field_name == "button":
            self.start_element = f"((//div[contains(@class, 'mini-modal') and contains(@style, 'display: block')])/preceding-sibling::div[@class='mini-panel mini-window mini-window-drag'])[last()]"
        self.pop_box = self.new_driver.find_e(By.XPATH, self.start_element)
        logging.info(f'drag_window的xpath：{self.start_element}')
        logging.info(f"【新增页面】的属性为属性: {all_attributes(self.pop_box)}")
        # print(f"【弹出框页面】的id属性为{self.pop_box.get_attribute('id')}")

    def panel_viewport(self):
        # 下面有body和footer
        xpath = './/div[@class="mini-panel-viewport"]'
        panel_viewport_element = self.new_driver.find_e(By.XPATH, xpath, self.pop_box)
        if panel_viewport_element is None:
            logging.warning(f"panel_viewport_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到panel_viewport_element元素")
        logging.info(f"panel_viewport_element 属性: {all_attributes(panel_viewport_element)}")
        return panel_viewport_element

    '''
    panel_toolbar
    '''

    # 下拉【弹出框】中的查询按钮和输入框
    def panel_toolbar(self):
        xpath = './/div[@class="mini-panel-toolbar"]'
        panel_toolbar_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_viewport())
        if panel_toolbar_element is None:
            logging.warning(f"panel_toolbar_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到panel_toolbar_element元素")
        logging.info(f"panel_toolbar_element 属性: {all_attributes(panel_toolbar_element)}")
        return panel_toolbar_element

    # def button(self,button_name):
    #     xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text()="{button_name}"]'
    #     button_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_toolbar())
    #     if button_element is None:
    #         logging.warning(f"panel_toolbar_element未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"button_element")
    #     logging.info(f"button_element 属性: {all_attributes(button_element)}")
    #     return button_element

    # 输入框（下拉弹出框的，查询输入框）
    def textbox(self):
        xpath = './/span[@class="mini-textbox"]//span[@class="mini-textbox-border"]//input'
        textbox_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_toolbar())
        if textbox_element is None:
            logging.warning(f"textbox_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到textbox_element元素")
        logging.info(f"textbox_element 属性: {all_attributes(textbox_element)}")
        return textbox_element

    '''
    panel-body
    '''

    def panel_body(self):
        xpath = './/div[@class="mini-panel-body"]'
        panel_body_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_viewport())
        if panel_body_element is None:
            logging.warning(f"panel_body_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到panel_body_element元素")
        logging.info(f"panel_body_element 属性: {all_attributes(panel_body_element)}")
        return panel_body_element

    def body_frame(self):
        xpath = './/iframe'
        body_frame_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_body())
        if body_frame_element is None:
            logging.warning(f"body_frame_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到body_frame_element元素")
        logging.info(f"body_frame_element 属性: {all_attributes(body_frame_element)}")
        logging.info(f"body_frame_element 属性 src: {body_frame_element.get_attribute('src')}")
        # print(f"body_frame_element 属性 src: {body_frame_element.get_attribute('src')}")
        return body_frame_element

    def mini_fit(self):
        xpath = './/div[@class="mini-fit"]'
        mini_fit_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_body())
        if mini_fit_element is None:
            logging.warning(f"mini_fit_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到mini_fit_element元素")
        logging.info(f"mini_fit_element 属性: {all_attributes(mini_fit_element)}")
        return mini_fit_element

    '''
    mini_fit
    '''

    def mini_fit_text(self):
        # xpath = './/span[@class="mini-textbox mini-textarea"]//span[@class="mini-textbox-border"]//textarea[@class="mini-textbox-input"]'
        xpath = './/span[contains(@class,"mini-textbox mini-textarea" )]//span[@class="mini-textbox-border"]//textarea[@class="mini-textbox-input"]'
        mini_fit_text_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_body())
        if mini_fit_text_element is None:
            logging.warning(f"mini_fit_text_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到mini_fit_text_element元素")
        logging.info(f"mini_fit_text_element 属性: {all_attributes(mini_fit_text_element)}")
        return mini_fit_text_element

    # def mini_fit_button(self, button_name):
    #     xpath = f'.//div[@id="activiti-btns"]//span[@class="mini-button-text  mini-button-icon-text " and text()= "{button_name}"]'
    #     mini_fit_button_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_body())
    #     if mini_fit_button_element is None:
    #         logging.warning(f"mini_fit_button_element未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到mini_fit_button_element元素")
    #     logging.info(f"mini_fit_button_element 属性: {all_attributes(mini_fit_button_element)}")
    #     return mini_fit_button_element

    def panel_footer(self):
        xpath = './/div[@class="mini-panel-footer"]'
        panel_footer_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_viewport())
        if panel_footer_element is None:
            logging.warning(f"panel_footer_element未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"panel_footer_element 属性: {all_attributes(panel_footer_element)}")
        return panel_footer_element

    '''
    上面是定位元素
    下面是具体操作
    '''

    # # 获取下方的按钮
    # def footer_button(self, button_name):
    #     xpath = f'.//span[@class="mini-button-text  mini-button-icon-text " and text()="{button_name}"]'
    #     footer_button_element = self.new_driver.find_e(By.XPATH, xpath, self.panel_footer())
    #     if footer_button_element is None:
    #         logging.warning(f"未能找到footer_button_element元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到footer_button_element元素")
    #     logging.info(f"footer_button_element 属性: {all_attributes(footer_button_element)}")
    #     return footer_button_element

    # 工作流输入
    def workflow_input(self, text):
        self.mini_fit_text().send_keys(text)

    # 工作流按钮
    # def workflow_button(self, button_name):
    #     self.mini_fit_button(button_name).click()
