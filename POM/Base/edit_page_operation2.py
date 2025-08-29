import logging
import time

from selenium.webdriver import ActionChains, Keys
from POM.Base.Base_field_attribute import FieldAttribute
from POM.Base.Base_find_element import Find
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.query_page_operation2 import QueryPageNew
from POM.Miracle_Page.input_box import InputBox


class EditPageNew:
    def __init__(self, webdriver, json_path,tabs=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.base = BasePageOperation(self.webdriver)
        if not tabs:
            self.edit_page = self.base.edit_form
        else:
            self.edit_page = self.base.tabs_edit_form2
        fi = FieldAttribute(json_path)
        self.data = fi.data

    @property
    def edit_input_box(self):
        edit_input = self.edit_page.fields_wrapper()
        input_box = InputBox(self.webdriver, edit_input)
        return input_box

    def edit_input(self, is_drag=False,**query_data):
        """
        :param is_drag: 判断这个编辑页面是edit属性，还是drag属性
        :param query_data: 输入框输入的内容
        """
        for i, j in query_data.items():
            field_id = self.data[i]['ID']
            field_type = self.edit_input_box.input_box_properties(field_id)['class']
            # print(f'{i}字段的clss属性:', field_type)
            if 'mini-combobox' in field_type:
                self.edit_combobox(field_id, j)
            elif 'mini-combotree' in field_type:
                self.edit_combotree(field_id, j)
            elif 'mini-textarea' in field_type:
                self.edit_textarea(field_id, j)
            elif 'mf-popupwindow' in field_type:
                popup_field = self.data[i]["url"]
                # new_field1 = FieldAttribute(data=popup_field)
                # new_field = new_field1.data
                # query_page = QueryPageNew(self.webdriver, popup_field)
                if not is_drag:
                    self.list_pop(['edit'], popup_field, pop_name=field_id, is_edit=True, **j)
                else:
                    self.list_pop(['drag'], popup_field, pop_name=field_id, is_edit=True, **j)
            else:
                self.edit_text(field_id, j)
        # print(f'切换到目标iframe成功', self.base.iframe.edit_button_text())

    # 需要修改
    def list_pop(self, targets, field_attributes, pop_name, p_iframe=None, is_edit=True, **query_data):
        # print(f'list_pop【{pop_name}】字段属性为{field_attributes}')
        self.new_driver.clear_pop(pop_name)
        if is_edit:
            self.edit_input_box.input_box_button(pop_name)
        else:
            self.base.query_box_table.list_pop_button(pop_name)
        self.base.switch_to_pop_iframe(pop_name)
        query_page = QueryPageNew(self.webdriver,field_attributes)
        for i, j in query_data.items():
            field_id = query_page.data[i]['ID']
            self.base.query_box_table.move_to_element(field_id)
            field_type = self.base.query_input_class.input_box_properties(field_id)['class']
            # print(f'{i}字段的clss属性:', field_type)
            if 'mini-combobox' in field_type:
                query_page.list_combobox(field_id, j)
            elif 'mini-combotree' in field_type:
                query_page.list_combotree(field_id, j)
            elif 'mf-popupwindow' in field_type:
                popup_field = query_page.data[i]["url"]
                # new_field1 = FieldAttribute(data=popup_field)
                # new_field = new_field1.data
                logging.info(f'pop方法中的else方法弹出框的list_field数据为：{popup_field}')
                # list_pop(self, targets, field_attributes, pop_name, p_iframe=None, **query_data)
                self.list_pop(targets=['pop'], field_attributes=popup_field, pop_name=field_id, p_iframe=pop_name,
                              is_edit=False,
                              **j)
            else:
                query_page.list_text(field_id, j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        time.sleep(0.2)
        if not self.base.list_table.tr_03():
            print('没有查询到数据')
            logging.error(f'没有找到数据，请检查输入数据是否正确！')
            raise ValueError('没有查询到数据')
        else:
            self.base.list_table.choose_row01()
        # print(f'【{pop_name}】字段选择完成')
        query_page.footer_button(pop_name, '确定')
        logging.info(f'p_iframe= {p_iframe}')
        self.base.switch_target_iframe(targets, p_iframe)

    # 编辑页文本框输入
    def edit_text(self, field_id, text):
        element = self.edit_input_box.input_box(field_id)
        self.new_driver.element_send_keys(element, text)

    def edit_textarea(self, field_id, text):
        element = self.edit_input_box.textarea_box(field_id)
        self.new_driver.element_send_keys(element, text)

    def get_is_popup(self, field_id):
        #点击按钮
        self.edit_input_box.input_box_button(field_id)
        time.sleep(0.2)
        #获取元素属性
        properties= self.edit_input_box.is_popup(field_id)
        # print(f'properties属性为：{properties}')
        if 'mini-buttonedit-popup' in properties['class']:
            # print('下拉选择框')
            return True
        else:
            # print('下拉弹出框')
            return False

    def edit_combobox(self, field_id, text):
        if self.get_is_popup(field_id):
            self.base.dropdown_table.combobox_choose(text)
        else:
            self.webdriver.switch_to.default_content()
            button_d = self.base.button_dragwindow
            element = button_d.textbox()
            self.new_driver.element_send_keys(element, text)
            self.base.drag_list_table.choose_row01_new()
            self.base.switch_to_edit_iframe()

    def edit_combotree(self, field_id, text):
        if self.get_is_popup(field_id):
            self.base.dropdown_treetable.combotree_choose(text)

    # 下拉弹出框
    # def edit_drag_combobox(self, field_id, text):
    #     self.edit_page.edit_down_button(field_id)
    #     self.webdriver.switch_to.default_content()
    #     button_d = self.base.button_dragwindow
    #     element = button_d.textbox()
    #     self.new_driver.element_send_keys(element, text)
    #     self.base.drag_list_table.choose_row01_new()
    #     self.base.switch_to_edit_iframe()

    def edit_checkbox(self):
        print('😊功能开发中', self.edit_page)
        pass

    def edit_radiobutton(self):
        print('😊功能开发中', self.edit_page)
        pass

    def edit_checkbox_list(self):
        print('😊功能开发中', self.edit_page)
        pass

    # 点击按钮，获取页面提示信息，如果这个提示框有按钮可以点击按钮
    # (需要确认这个提示框信息是在edit_form中)
    def edit_pop_message(self, button_name=None,is_default=True):
        if is_default:
            self.webdriver.switch_to.default_content()
        if button_name:
            self.base.dragmsg_box.get_reminder_msg_pop_optimize(button_name)
        else:
            msg = self.base.dragmsg_box.get_reminder_msg_pop_optimize(button_name)
            return msg

    #获取所有的只读字段的文本
    def get_only_read_text(self,*field_name):
        text_new = {}
        for i in field_name:
            field_id = self.data[i]['ID']
            # print(field_id)
            class_element= self.edit_input_box.input_box_properties(field_id)['class']
            if 'mini-textarea' in class_element:
                text = self.edit_input_box.get_textarea_text(field_id)
                text_new[i] = text
            else:
                text = self.edit_input_box.get_input_text(field_id)
                text_new[i] = text
        return text_new


    #新增保存获取必填信息
    def edit_process(self,**query_data):
        results = []
        for i, j in query_data.items():
            new_dict = {i: j}
            # print(new_dict)
            self.base.edit_button_class.button('保存')
            error_msg = self.base.tip_message()
            # print(f'必填校验结果为：{error_msg}')
            results.append(error_msg)
            # self.switch_to_drag_iframe()
            self.base.switch_to_edit_iframe()
            time.sleep(0.5)
            self.edit_input(**new_dict)
        return results

    #新增保存获取必填信息
    def edit_process_new(self,**query_data):
        results = []
        self.base.edit_button_class.buttons('保存')
        error_msg = self.base.tip_message()
        # print(f'必填校验结果为：{error_msg}')
        results.append(error_msg)
        self.base.switch_to_edit_iframe()
        time.sleep(0.5)
        for i, j in query_data.items():
            new_dict = {i: j}
            # print(new_dict)
            self.base.edit_button_class.buttons('保存')
            error_msg = self.base.tip_message()
            # print(f'必填校验结果为：{error_msg}')
            results.append(error_msg)
            # self.switch_to_drag_iframe()
            self.base.switch_to_edit_iframe()
            time.sleep(0.5)
            self.edit_input(**new_dict)
        return results


