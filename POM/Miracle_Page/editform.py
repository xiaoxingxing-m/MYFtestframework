import logging


from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.iframe import IframeNew

from commons.utils import all_attributes

'''
-class="mini-fit"（来自iframe）
--class="mini-layout mini-layout-2"  id="edit-layout"
    class="mini-tabs-2"  (右侧没有子表)
        form id="edit-form"  
            class="mini-fit mini-toolbar" id="form-body"
                id="fields-wrapper"
                    "fields-wrapper"
                    "fields-wrapper" id="审批信息" 参考煤炭（行政收文）
    class="mini-tabs mini-tabs-2 mini-tabs-position-top" (右侧有子表)
        table  class="mini-tabs-table"
'''


class EditFormNew:
    def __init__(self, webdriver, p_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.p_element = p_element


    def edit_form(self):
        xpath = './/form[@id="edit-form"]'
        edit_form_element = self.new_driver.find_e(By.XPATH, xpath, self.p_element)
        if edit_form_element is None:
            logging.warning(f"未能找到edit_form元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到edit_form元素")
        logging.info(f"edit_form_element 属性: {all_attributes(edit_form_element)}")
        return edit_form_element


    # 下面是fields_wrapper和mini -fit bottom_tabs
    def form_body(self):
        xpath = './/div[@class="mini-fit mini-toolbar" and @id="form-body"]'
        form_body_element = self.new_driver.find_e(By.XPATH, xpath, self.edit_form())
        if form_body_element is None:
            logging.warning(f"未能找到form_body元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到form_body元素")
        logging.info(f"form_body_element 属性: {all_attributes(form_body_element)}")
        return form_body_element

    # 编辑页字段
    # fields_wrapper  字段+id="审批信息"<fieldset>(style="display: none;")
    # ul class="field-ul"---
    # li class="field-li"
    # span class="field-item"
    def fields_wrapper(self):
        xpath = './/div[@id="fields-wrapper"]'
        fields_wrapper_element = self.new_driver.find_e(By.XPATH, xpath, self.form_body())
        if fields_wrapper_element is None:
            logging.warning(f"未能找到fields_wrapper元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到fields_wrapper元素")
        logging.info(f"fields_wrapper_element 属性: {all_attributes(fields_wrapper_element)}")
        return fields_wrapper_element

    '''
    底部list （measure_point）（郑州房产）
    '''
    #点击展开或者关闭说明label按钮
    def legend_label_button(self,label_name):
        xpath = f'.//span[@class="legend-label" and text()="{label_name}"]/preceding-sibling::span[@class="legend-icon fa"]'
        legend_label_button_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
        if legend_label_button_element is None:
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到legend_label_button_element元素")
        logging.info(f"legend_label_button_element 属性: {all_attributes(legend_label_button_element)}")
        legend_label_button_element.click()

    # wrapper_iframe
    def iframe_wrapper(self,label_name):
        xpath = f'.//span[@class="legend-label" and text()="{label_name}"]/parent::legend/following-sibling::div[@class="iframe-wrapper section"]//iframe'
        iframe_wrapper_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
        if iframe_wrapper_element is None:
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到iframe_wrapper元素")
        logging.info(f"iframe_wrapper 属性: {all_attributes(iframe_wrapper_element)}")
        return iframe_wrapper_element

    # class ="mini-tabs clear-float mini-tabs-position-top"
    # 底部选项卡，下面是一个table
    def bottom_tabs(self):
        xpath = './/div[@class="mini-tabs clear-float mini-tabs-position-top" and @id="bottom-tabs"]'
        bottom_tabs_element = self.new_driver.find_e(By.XPATH, xpath, self.form_body())
        if bottom_tabs_element is None:
            logging.warning(f"未能找到bottom_tabs_element元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到bottom_tabs_element元素")
        logging.info(f"bottom_tabs_element 属性: {all_attributes(bottom_tabs_element)}")
        return bottom_tabs_element

    '''
    上面是元素，下面是操作
    '''

    # def submit_workflow(self, button_name):
    #     logging.info("开始执行提交流程操作")
    #     iframe = IframeNew(self.webdriver)
    #     iframe.edit_button('流程操作')
    #     iframe.menu_button(button_name).click()



    # # 弹出框按钮  class="mini-buttonedit-icon "
    # # 获取所有的字段   @class="field-label" mini-required
    def edit_fields(self):
        xpath = f'.//li[@class="field-li"]/span[@class="field-item"]/label[contains(@class, "field-label")]'
        # field_li_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
        field_li_elements = self.fields_wrapper().find_elements(By.XPATH, xpath)
        if field_li_elements is None:
            logging.warning(f"field_li_elements方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到field_li_elements元素")
        # logging.info(f"list_button_element属性：{field_li_elements.get_attribute('class')}")
        c = [i.text for i in field_li_elements if i.text]
        return c



    # # 获取输入框的值
    # def get_input_text(self, field_id):
    #     # xpath = f'.//input[@class="mini-textbox-input" and @name="{field_id}"]'
    #     xpath = f'.//span[@id="{field_id}"]'
    #     label_text_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if label_text_element is None:
    #         logging.warning(f"未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 text_input_element 元素")
    #     logging.info(f"text_input_element 属性:{all_attributes(label_text_element)}")
    #     js_script = "return arguments[0].innerText;"
    #     text = self.webdriver.execute_script(js_script, label_text_element)
    #     # print(f"text的值为：{text}")
    #     return text
    #
    # # 获取textarea的值
    # def get_textarea_text(self, field_id):
    #     xpath = f'.//span[@id="{field_id}"]//span//textarea'
    #     label_text_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if label_text_element is None:
    #         logging.warning(f"未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 text_input_element 元素")
    #     logging.info(f"text_input_element 属性:{all_attributes(label_text_element)}")
    #     js_script = "return arguments[0].value;"
    #     text = self.webdriver.execute_script(js_script, label_text_element)
    #     return text
    #     # 获取普通元素的文本（如 div、span）js_script = "return arguments[0].innerText;"
    #     # 获取包含隐藏文本的内容 js_script = "return arguments[0].textContent;"
    #     # 获取 input/textarea 的值：js_script = "return arguments[0].value;"
    #
    # # 点击编辑页面的弹出框按钮
    # def edit_pop_button(self, field_id):
    #     xpath = f'.//span[@id="{field_id}"]//span[@class="mini-buttonedit-button mini-buttonedit-trigger" ]'
    #     pop_up_button_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if pop_up_button_element is None:
    #         logging.warning(f"pop_up_button_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 menu_element 元素")
    #     logging.info(f"list_button_element属性：{pop_up_button_element.get_attribute('class')}")
    #     pop_up_button_element.click()
    #
    # #下拉按钮
    # def edit_down_button(self, field_id):
    #     xpath = f'.//span[@id="{field_id}"]//span[@class="mini-buttonedit-border"]//span[@class="mini-buttonedit-buttons"]'
    #     choose_data_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if choose_data_element is None:
    #         logging.warning(f"choose_data_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到choose_data_element元素")
    #     logging.info(f"choose_data_element属性：{choose_data_element.get_attribute('class')}")
    #     choose_data_element.click()
    #
    #
    # #文本输入框元素
    # def edit_input_box(self, field_id):
    #     xpath = f'.//span[@id="{field_id}"]//input[@id="{field_id}$text"]'
    #     logging.info(f"xpath={xpath}")
    #     # print("xpath=", xpath)
    #     textbox_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if textbox_element is None:
    #         logging.warning(f"textbox_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 textbox_element 元素")
    #     logging.info(f"textbox_element属性：{textbox_element.get_attribute('class')}")
    #     return textbox_element
    #
    # #文本输入框元素
    # def edit_textarea_box(self, field_id):
    #     xpath = f'.//span[@id="{field_id}"]//textarea[@id="{field_id}$text"]'
    #     logging.info(f"xpath={xpath}")
    #     # print("xpath=", xpath)
    #     textarea_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if textarea_element is None:
    #         logging.warning(f"textbox_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 textarea_element 元素")
    #     logging.info(f"textarea_element：{textarea_element.get_attribute('class')}")
    #     return textarea_element
    #
    #
    #
    #
    # #获取这个输入框的属性
    # def input_box_properties(self,field_id):
    #     xpath = f'.//span[@id="{field_id}"]'
    #     input_box_properties_element = self.new_driver.find_e(By.XPATH, xpath, self.fields_wrapper())
    #     if input_box_properties_element is None:
    #         logging.warning(f"textbox_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 menu_element 元素")
    #     logging.info(f"input_box_properties_element 属性: {all_attributes(input_box_properties_element)}")
    #     return all_attributes(input_box_properties_element)
    #
    #
    # def all_input_box_properties(self, ):
    #     xpath = './/li[@class="field-li" and not(contains(@style,"display: none;"))]'
    #     items = self.fields_wrapper().find_elements(By.XPATH, xpath)
    #     dict1 = {}
    #     for i in items:
    #         xpath = './/label[contains(@class,"field-label")]'
    #         label_text_element = self.new_driver.find_e(By.XPATH, xpath, i)
    #
    #         # print(label_text_element.text)
    #         xpath2 = './/span[@id]'
    #         element2 = self.new_driver.find_e(By.XPATH, xpath2, i)
    #         if not element2:
    #             xpath3 = './/div[@id]'
    #             element3 = self.new_driver.find_e(By.XPATH, xpath3, i)
    #             a = all_attributes(element3)['id']
    #             # print(all_attributes(element3)['id'])
    #         else:
    #             # print(all_attributes(element2)['id'])
    #             a = all_attributes(element2)['id']
    #         dict1[label_text_element.text] = {'ID': a}
    #     return dict1




