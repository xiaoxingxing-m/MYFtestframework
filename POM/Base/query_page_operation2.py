import logging
import time

from selenium.webdriver import ActionChains, Keys

from POM.Base.Base_field_attribute import FieldAttribute
from POM.Base.Base_find_element import Find
from POM.Base.Base_page_operation import BasePageOperation
from commons.decorator import time_decorator
from log.Log_Configuration import configure_logging

configure_logging()


class QueryPageNew:
    def __init__(self, webdriver, json_path):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.base = BasePageOperation(self.webdriver)
        fi = FieldAttribute(json_path)
        self.data = fi.data
        # print(f'字段属性为{self.data}')

    def get_is_popup(self, field_id):
        # 点击按钮
        self.base.query_input_class.input_box_button(field_id)
        time.sleep(0.1)
        # 获取元素属性
        properties = self.base.query_input_class.is_popup(field_id)
        # print(f'properties属性为{properties}')
        if 'mini-buttonedit-popup' in properties['class']:
            # print('下拉选择框')
            return True
        else:
            # print('下拉弹出框')
            return False

    # 移动到对应的输入框

    def list_text(self, field_id, text):
        element = self.base.query_input_class.input_box(field_id)
        self.new_driver.element_send_keys(element, text)

    # 下拉选择框 直接选择，不是输入后选择
    def list_combobox(self, field_id, text):
        if self.get_is_popup(field_id):
            # print('是下拉选择框，开始选择数据')
            self.base.dropdown_table.combobox_choose(text)

    def list_combotree(self, field_id, text):
        if self.get_is_popup(field_id):
            self.base.dropdown_treetable.combotree_choose(text)

    '''
        返回主列表页：switch_to_list_iframe()
        返回弹出框列表页：switch_to_pop_iframe(p_iframe)
        返回编辑页：switch_to_edit_iframe()
        返回编辑下面的列表页：switch_to_edit_iframe()---switch_to_foot_tabs_iframe()
        返回编辑页右侧列表页：switch_to_edit_iframe()----switch_to_main_tabs_iframe()
        返回编辑页右侧列表页下发的编辑页：switch_to_edit_iframe()----switch_to_main_tabs_iframe()--switch_to_foot_tabs_iframe()
        '''

    # 查询后重置条件，继续查询，将查询数据添加到列表中
    # 重置查询流程
    def list_process(self,targets, **query_data):
        results = []
        for key, value in query_data.items():
            single_dict = {key: value}
            # print(f'single_dict属性为{single_dict}')
            self.list_input(targets, **single_dict)
            self.base.list_button_class.button('查询')
            self.base.list_form.load_data()
            data = self.base.list_form.get_list_data()
            data_new = [i[2:] for i in data]
            results.append(data_new)
            # self.base.switch_target_iframe(targets)
            self.base.list_form.reset_query()
        return results

    def list_process_counts(self, targets, **query_data):
        results = []
        for key, value in query_data.items():
            single_dict = {key: value}
            # print(f'single_dict属性为{single_dict}')
            self.list_input(targets, **single_dict)
        self.base.list_button_class.button('查询')
        counts = self.base.list_form.data_count()
        results.append(counts)
        self.base.list_form.reset_query()
        return results

    # 优化：输入所有的查询条件后，查询数据，然后重置查询条件
    # button=False  判断重置条件是否按钮
    def list_process_counts_new(self, targets, list_name,button=False):
        results = []
        for i in list_name:
            for key, value in i.items():
                single_dict = {key: value}
                self.list_input(targets, **single_dict)
            self.base.list_button_class.button('查询')
            counts = self.base.list_form.data_count()
            results.append(counts)
            if not button:
                self.base.list_form.reset_query()
            else:
                self.base.list_button_class.button('重置条件')
        return results

    @time_decorator
    def list_input(self, targets, **query_data):
        # print(f'字段属性为{self.data}')
        for i, j in query_data.items():
            field_id = self.data[i]['ID']
            self.base.query_box_table.move_to_element(field_id)
            field_type = self.base.query_input_class.input_box_properties(field_id)['class']
            # print(f'{i}字段的clss属性:', field_type)
            if 'mini-combobox' in field_type:
                self.list_combobox(field_id, j)
            elif 'mini-combotree' in field_type:
                self.list_combotree(field_id, j)
            elif 'mf-popupwindow' in field_type:
                popup_field = self.data[i]["url"]
                new_field1 = FieldAttribute(data=popup_field)
                new_field = new_field1.data
                self.list_pop(targets, new_field, label_name=None, pop_name=field_id, **j)
            else:
                self.list_text(field_id, j)
        # print(f'切换到目标iframe成功', self.base.list_form.list_button_text())

    def list_pop(self, targets, field_attributes, pop_name, p_iframe=None, label_name=None, **query_data):
        # print(f'list_pop【{pop_name}】字段属性为{field_attributes}')
        self.new_driver.clear_pop(pop_name)
        self.base.query_input_class.input_box_button(pop_name)
        self.base.switch_to_pop_iframe(pop_name)
        for i, j in query_data.items():
            field_id = field_attributes[i]['ID']
            # field_id = self.data[i]['ID']
            self.base.query_box_table.move_to_element(field_id)
            field_type = self.base.query_input_class.input_box_properties(field_id)['class']
            # print(f'{i}字段的clss属性:', field_type)
            if 'mini-combobox' in field_type:
                self.list_combobox(field_id, j)
            elif 'mini-combotree' in field_type:
                self.list_combotree(field_id, j)
            elif 'mf-popupwindow' in field_type:
                popup_field = field_attributes[i]["url"]
                # popup_field = self.data[i]["url"]
                new_field1 = FieldAttribute(data=popup_field)
                new_field = new_field1.data
                logging.info(f'pop方法中的else方法弹出框的list_field数据为：{new_field}')
                # list_pop(self, targets, field_attributes, pop_name, p_iframe=None, **query_data)
                self.list_pop(targets=['pop'], field_attributes=new_field, pop_name=field_id, p_iframe=pop_name,
                              **j)
            else:
                self.list_text(field_id, j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        time.sleep(0.2)
        if not self.base.list_table.tr_03():
            print('没有查询到数据')
            logging.error(f'没有找到数据，请检查输入数据是否正确！')
            raise ValueError('没有查询到数据')
        else:
            self.base.list_table.choose_row01()
        self.footer_button(pop_name, '确定')
        logging.info(f'p_iframe= {p_iframe}')
        self.base.switch_target_iframe(targets, p_iframe, label_name)

    # 按钮弹出框输入
    def drag_input(self, targets, label_name=None, **query_data):
        self.base.switch_to_drag_iframe()
        for i, j in query_data.items():
            field_id = self.data[i]['ID']
            self.base.query_box_table.move_to_element(field_id)
            field_type = self.base.query_input_class.input_box_properties(field_id)['class']
            # print(f'{i}字段的clss属性:', field_type)
            if 'mini-combobox' in field_type:
                self.list_combobox(field_id, j)
            elif 'mini-combotree' in field_type:
                self.list_combotree(field_id, j)
            elif 'mf-popupwindow' in field_type:
                popup_field = self.data[i]["url"]
                new_field1 = FieldAttribute(data=popup_field)
                new_field = new_field1.data
                logging.info(f'pop方法中的else方法弹出框的list_field数据为：{new_field}')
                # list_pop(self, targets, field_attributes, pop_name, p_iframe=None, **query_data)
                self.list_pop(targets=["drag"], field_attributes=new_field, pop_name=field_id, **j)
            else:
                self.list_text(field_id, j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        time.sleep(0.2)
        if not self.base.list_table.tr_03():
            print('没有查询到数据')
            logging.error(f'没有找到数据，请检查输入数据是否正确！')
            raise ValueError('没有查询到数据')
        else:
            self.base.list_table.choose_row01()
        self.footer_button2('确定')
        self.base.switch_target_iframe(targets, label_name)

    def footer_button(self, pop_name, button_name):
        if not button_name:
            raise ValueError("必须传入至少一个模块名称")
        # self.new_driver.webdriver.switch_to.default_content()
        self.webdriver.switch_to.default_content()
        logging.info('已经切换回主iframe')
        logging.info(f'当前输入的按钮为：{button_name}')
        self.base.foot_button_class2(pop_name).button(button_name)

    # 用于【按钮】弹出列表页框底部的按钮，如批量添加设备
    def footer_button2(self, button_name):
        if not button_name:
            raise ValueError("必须传入至少一个模块名称")
        # self.new_driver.webdriver.switch_to.default_content()
        self.webdriver.switch_to.default_content()
        logging.info('已经切换回主iframe')
        logging.info(f'当前输入的按钮为：{button_name}')
        self.base.foot_button_class.button(button_name)

    def drag_message(self, button_name=None, is_default=True):
        if is_default:
            self.webdriver.switch_to.default_content()

        if button_name:
            self.base.dragmsg_box.get_reminder_msg_pop_optimize(button_name)
        else:
            msg = self.base.dragmsg_box.get_reminder_msg_pop_optimize(button_name)
            return msg

    # 正常删除流程
    def delete_process(self, targets, **query_data):
        try:
            self.list_input(targets, **query_data)
            self.base.list_button_class.button('查询')
            count = self.base.list_form.data_count()
            try:
                self.base.list_table.choose_row01()
            except Exception as e:
                print('没有找到数据')
                logging.error(f'没有找到数据，请检查输入数据是否正确！')
                logging.error(f'错误信息为：{e}')
            self.base.list_button_class.button('删除')
            self.webdriver.switch_to.default_content()
            self.drag_message('确定')
            # self.base.switch_target_page(targets)
            self.base.switch_target_iframe(targets)
            return count
        except Exception as e:
            logging.error(f"[Error] 删除流程执行失败: {e}")

    # 无法删除提示流程
    def not_delete_process(self, targets, **query_data):
        try:
            self.list_input(targets, **query_data)
            self.base.list_button_class.button('查询')
            count = self.base.list_form.data_count()
            try:
                self.base.list_table.choose_row01()
            except Exception as e:
                logging.error(f'没有找到数据，请检查输入查询条件是否正确！')
                logging.error(f'错误信息为：{e}')
            self.base.list_button_class.button('删除')
            msg = self.base.tip_message()
            return msg, count
        except Exception as e:
            logging.error(f"[Error] 删除流程执行失败: {e}")
