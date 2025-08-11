import time

from POM.BaseNew.Base_page_operation import BasePageOperation
from POM.Net_page_new.popper import Popper
from POM.Net_page_new.popup import PopUp
from commons.utils import load_json, all_attributes
from log.Log_Configuration import configure_logging

configure_logging()


class BaseProcess(BasePageOperation):

    def __init__(self, webdriver):
        super().__init__(webdriver)

    # 下拉选择数据，有的可以输入选择，有的无法输入直接选择

    def input_method(self, field_name):
        element = self.edit_page.text_textarea(field_name)
        attributes = all_attributes(element)
        main_type =  attributes['class'].split()[0]
        return main_type
    def combobox_input(self, field_name, field_value):
        c_attribute = self.edit_page.combobox_attribute(field_name)
        if 'readonly' in c_attribute:
            # self.edit_page.combobox_button(field_name)
            self.popper_list.get_data(field_value).click()
        else:
            self.edit_page.text_input(field_name, field_value)
            self.popper_list.drop_down_list_choose_01()
            time.sleep(0.2)

    def combotree_input(self,field_value):
        # self.edit_page.combobox_button(field_name)
        field_value_list = field_value.split(',')
        # print(field_value_list)
        if len(field_value_list) == 1:
            self.popper_tree.tree_choose(field_value)
        else:
            for i in field_value_list[:-1]:

                self.popper_tree.tree_node_button(i)
            self.popper_tree.tree_choose(field_value_list[-1])

    # 判断弹出框是树还是列表
    def combobox_tree(self, field_name):
        self.edit_page.combobox_button(field_name)
        popper = Popper(self.webdriver)
        dropdown = popper.dropdown()
        attributes = all_attributes(dropdown)
        print('弹出框属性：', attributes)
        if 'el-tree-select__popper' in attributes['class']:
            return True
        else:
            return False

    def input_operation(self, **query_data):
        for i, j in query_data.items():
            input_method = self.input_method(i)
            # print('输入框类型：', input_method)
            if 'el-input' in input_method or 'el-input-number' in input_method:
                # print('文本输入框')
                self.edit_page.text_input(i, j)
            elif 'el-textarea' in input_method:
                self.edit_page.textarea_input(i, j)
            elif 'el-select' in input_method:
                if self.combobox_tree(i):
                    # print('树结构')
                    self.combotree_input(j)
                else:
                    # print('列表结构')
                    self.combobox_input(i,j)
        # self.pop_form.footer_button('确定')
    #
    # def query(self, **query_data):
    #     fields = self.fields
    #     all_data = []
    #     for i, j in query_data.items():
    #         self.list_page.button('查询')
    #         field_type = fields[i][0]
    #         if field_type == 'textbox':
    #             self.edit_form.text_input(i, j)
    #         elif field_type == 'combobox':
    #             self.combobox_input(i, j)
    #         elif field_type == 'textarea':
    #             self.edit_form.textarea_input(i, j)
    #         elif field_type == 'group':
    #             self.edit_form.group_input(i, j)
    #         elif field_type == 'combotree':
    #             self.edit_form.combobox_button(i)
    #             self.input_choose_tree(j)
    #     # time.sleep(1)
    #     self.edit_form.edit_button_class('搜索')
    #
    # def query_process01(self, **query_data):
    #     fields = self.fields
    #     all_data = []
    #     for i, j in query_data.items():
    #         self.list_page.button('查询')
    #         field_type = fields[i][0]
    #         if field_type == 'textbox':
    #             self.edit_form.text_input(i, j)
    #         elif field_type == 'combobox':
    #             self.combobox_input(i, j)
    #         elif field_type == 'textarea':
    #             self.edit_form.textarea_input(i, j)
    #         elif field_type == 'group':
    #             self.edit_form.group_input(i, j)
    #         elif field_type == 'combotree':
    #             self.edit_form.combobox_button(i)
    #             self.input_choose_tree(j)
    #         # time.sleep(1)
    #         self.edit_form.edit_button_class('搜索')
    #         self.edit_form.edit_button_class('重置')
    #         data = self.get_all_data()
    #         # print(data)
    #         all_data.append(data)
    #     return all_data
