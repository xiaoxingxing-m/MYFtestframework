import logging
import time
from datetime import datetime

from selenium.webdriver import ActionChains, Keys

from POM_NEW.Base.Base_field_attribute import FieldAttribute_new
from POM_NEW.Base.Base_page_operation import BasePageOperation
from POM_NEW.Miracle_Page.drag_messagebox import DragMessageBox
from commons.decorator import time_decorator


class BaseFieldOperation(BasePageOperation):
    def __init__(self, new_driver):
        super().__init__(new_driver)

    # 文本输入
    @time_decorator
    def text_input(self, field_attributes, text):
        element = self.list_form.list_textbox(field_attributes)
        self.new_driver.element_send_keys(element, text)

    # 下拉输入
    @time_decorator
    def combobox_input(self, field_attributes, text):
        self.list_form.list_choose_data(field_attributes, text)

    @time_decorator
    def edit_text_input(self, field_attributes, text):
        element = self.edit_form.edit_input_box(field_attributes)
        self.new_driver.element_send_keys(element, text)

    # 下拉输入
    @time_decorator
    def edit_combobox_input(self, field_attributes, text):
        self.edit_form.edit_choose_data(field_attributes, text)

    # 弹框输入
    @time_decorator
    def pop_input(self, which_form, pop_name, field_attributes, p_iframe=None, **query_data):
        logging.info(f'pop_input方法中的query_data为：{query_data}')
        logging.info(f'pop_input方法中的所有字段属性为：{field_attributes}')
        logging.info(f'pop_input方法中的弹出框ID：{pop_name}')
        self.new_driver.clear_pop(pop_name)
        if which_form == 'list_form':
            self.list_form.list_pop_button(pop_name)
        elif which_form == 'edit_form':
            self.edit_form.edit_pop_button(pop_name)
        self.switch_to_pop_iframe(pop_name)

        def field_page():
            slider = self.list_form.slider(field_attributes[i][3])
            # self.new_driver.webdriver.execute_script(
            #     "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", slider)
            self.new_driver.webdriver.execute_script(
                "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
                slider)
            time.sleep(0.2)

        for i, j in query_data.items():
            field_page()
            logging.info(f'【{i}】字段的输入格式为：{field_attributes[i][1]}')
            logging.info(f"i = {i}")
            logging.info(f'j = {j}')
            field_type = field_attributes[i][1]
            if field_type in {'textbox', 'datepicker', 'textarea'}:
                self.text_input(field_attributes[i][0], j)
            elif field_type == 'combobox':
                self.combobox_input(field_attributes[i][0], j)
            elif field_type == 'popupwindow':
                popup_list_field = field_attributes[i][4]
                new_list_field = FieldAttribute_new(query_data=popup_list_field).list_field()
                logging.info(f'pop方法中的else方法弹出框的list_field数据为：{new_list_field}')
                self.pop_input('list_form', field_attributes[i][0], new_list_field, pop_name, **j)
                # self.pop_input(field_attributes[i][0], new_list_field, pop_name, **j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        try:
            self.list_form.choose_row01()
        except Exception as e:
            print('没有找到数据')
            logging.error(f'没有找到数据，请检查输入数据是否正确！')
            logging.error(f'错误信息为：{e}')
        # if not self.list_form.choose_row01():
        #     print('没有找到数据')
        #     logging.warning('没有找到数据')
        # else:
        #     self.list_form.choose_row01()
        self.footer_button(pop_name, '确定')
        logging.info(f'p_iframe= {p_iframe}')
        if p_iframe:
            self.switch_to_pop_iframe(p_iframe)
        # else:
        #     self.switch_to_list_iframe()

    def edit_input(self, edit_field_attributes, **query_data):
        for i, j in query_data.items():
            logging.info(f'【{i}】字段的属性格式为：{edit_field_attributes[i][1]}')
            logging.info(f"i = {i}")
            logging.info(f'j = {j}')
            field_type = edit_field_attributes[i][1]
            if field_type in {'textbox', 'datepicker', 'textarea', 'numberbox', 'yearpicker'}:
                self.edit_text_input(edit_field_attributes[i][0], j)
            elif field_type == 'combobox':
                self.edit_combobox_input(edit_field_attributes[i][0], j)
            elif field_type == 'popupwindow':
                # 获取新的json
                # print(f'list_query_input方法中获取的list_field_attributes[i][4] = {list_field_attributes[i][4]}')
                popup_list_field = edit_field_attributes[i][2]
                new_json = FieldAttribute_new(query_data=popup_list_field)
                new_list_field = new_json.list_field()
                logging.info(f'list_query_input方法中获取的弹出框的list_field数据为：{new_list_field}')
                logging.info(
                    f'list_query_input方法中获取的list_field_attributes[i][0]数据为：{edit_field_attributes[i][0]}')
                logging.info(f'list_query_input方法中获取的**j数据为：{j}')
                self.pop_input('edit_form', edit_field_attributes[i][0], new_list_field, **j)
                self.switch_to_drag_iframe()

        self.iframe_form.edit_button_class('保存')

    # 整行输入
    @time_decorator
    def list_input(self, field_attributes, pop_name=None, p_iframe=None, **query_data):
        logging.info(f'pop_input方法中的query_data为：{query_data}')
        logging.info(f'所有字段属性为：{field_attributes}')
        logging.info(f'弹出框ID：{pop_name}')
        logging.info(f'父级弹出框为：{p_iframe}')
        if pop_name is not None:
            logging.info(f'清空默认值，并且跳转到弹出框：{pop_name}')
            self.new_driver.clear_pop(pop_name)
            self.list_form.list_pop_button(pop_name)
            self.switch_to_pop_iframe(pop_name)

        def field_page():
            slider = self.list_form.slider(field_attributes[i][3])
            # self.new_driver.webdriver.execute_script(
            #     "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", slider)
            self.new_driver.webdriver.execute_script(
                "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
                slider)
            time.sleep(0.2)

        for i, j in query_data.items():
            field_page()
            logging.info(f"输入的字段为：{i},属性为:{j}")
            field_type = field_attributes[i][1]
            if field_type in {'textbox', 'datepicker', 'textarea', 'numberbox'}:
                self.text_input(field_attributes[i][0], j)
            elif field_type == 'combobox':
                self.combobox_input(field_attributes[i][0], j)
            elif field_type == 'popupwindow':
                popup_list_field = field_attributes[i][4]
                # new_json = FieldAttribute_new(query_data=popup_list_field)
                new_list_field = FieldAttribute_new(query_data=popup_list_field).list_field()
                logging.info(f'弹出框【{field_attributes[i][0]}】的list_field数据为：{new_list_field}')
                logging.info(f'弹出框【{field_attributes[i][0]}】的父级弹出框数据为：{pop_name}')
                self.list_input(new_list_field, field_attributes[i][0], p_iframe=pop_name, **j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        if pop_name:
            try:
                self.list_form.choose_row01()
            except Exception as e:
                print('没有找到数据')
                logging.error(f'没有找到数据，请检查输入数据是否正确！')
                logging.error(f'错误信息为：{e}')
            # if not self.list_form.choose_row01():
            #     print('没有找到数据')
            #     logging.warning('没有找到数据')
            # else:
            #     self.list_form.choose_row01()
            self.footer_button(pop_name, '确定')
            if p_iframe:
                self.switch_to_pop_iframe(p_iframe)
            else:
                self.switch_to_main_list_iframe()

    @time_decorator
    # 去掉了直接跳转main_list_iframe功能
    def list_input_new(self, field_attributes, pop_name=None, p_iframe=None, **query_data):
        logging.info(f'pop_input方法中的query_data为：{query_data}')
        logging.info(f'所有字段属性为：{field_attributes}')
        logging.info(f'弹出框ID：{pop_name}')
        logging.info(f'父级弹出框为：{p_iframe}')
        if pop_name is not None:
            logging.info(f'清空默认值，并且跳转到弹出框：{pop_name}')
            self.new_driver.clear_pop(pop_name)
            self.list_form.list_pop_button(pop_name)
            self.switch_to_pop_iframe(pop_name)

        def field_page():
            slider = self.list_form.slider(field_attributes[i][3])
            # self.new_driver.webdriver.execute_script(
            #     "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", slider)
            self.new_driver.webdriver.execute_script(
                "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
                slider)
            time.sleep(0.2)

        for i, j in query_data.items():
            field_page()
            logging.info(f"输入的字段为：{i},属性为:{j}")
            field_type = field_attributes[i][1]
            if field_type in {'textbox', 'datepicker', 'textarea', 'numberbox'}:
                self.text_input(field_attributes[i][0], j)
            elif field_type == 'combobox':
                self.combobox_input(field_attributes[i][0], j)
            elif field_type == 'popupwindow':
                popup_list_field = field_attributes[i][4]
                new_list_field = FieldAttribute_new(query_data=popup_list_field).list_field()
                logging.info(f'弹出框【{field_attributes[i][0]}】的list_field数据为：{new_list_field}')
                logging.info(f'弹出框【{field_attributes[i][0]}】的父级弹出框数据为：{pop_name}')
                self.list_input_new(new_list_field, field_attributes[i][0], p_iframe=pop_name, **j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        if pop_name:
            try:
                self.list_form.choose_row01()
            except Exception as e:
                print('没有找到数据')
                logging.error(f'没有找到数据，请检查输入数据是否正确！')
                logging.error(f'错误信息为：{e}')
            self.footer_button(pop_name, '确定')
            if p_iframe:
                self.switch_to_pop_iframe(p_iframe)

    def single_input(self, field_attributes, query_data: dict, which_iframe='main_list_iframe', tab_name=None,
                     choose=False, pop_name=None):
        def field_page():
            slider = self.list_form.slider(field_attributes[i][3])
            self.new_driver.webdriver.execute_script(
                "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
                slider)
            time.sleep(0.2)

        for i, j in query_data.items():
            field_page()
            logging.info(f"输入的字段为：{i},属性为:{j}")
            field_type = field_attributes[i][1]
            if field_type in {'textbox', 'datepicker', 'textarea', 'numberbox'}:
                self.text_input(field_attributes[i][0], j)
            elif field_type == 'combobox':
                self.combobox_input(field_attributes[i][0], j)
            elif field_type == 'popupwindow':
                popup_list_field = field_attributes[i][4]
                new_list_field = FieldAttribute_new(query_data=popup_list_field).list_field()
                logging.info(f'弹出框【{field_attributes[i][0]}】的list_field数据为：{new_list_field}')
                logging.info(f'弹出框【{field_attributes[i][0]}】的父级弹出框数据为：{pop_name}')
                self.pop_input(field_attributes[i][0], new_list_field, p_iframe=pop_name, **j)
        if which_iframe == 'main_list_iframe':
            self.switch_to_main_list_iframe()
        elif which_iframe == 'edit_iframe':
            self.switch_to_drag_iframe()
            self.switch_to_tab2_iframe(tab_name, choose)
        self.list_form.list_button_class('查询')

    def list_process(self, field_attributes, which_iframe='main_list_iframe', tab_name=None, choose=False,
                     pop_name=None, **query_data):
        results = []
        for key, value in query_data.items():
            single_dict = {key: value}
            self.single_input(field_attributes, single_dict, which_iframe, tab_name, choose, pop_name)
            self.list_form.load_data()
            data = self.list_form.get_list_data()
            data_new = [i[2:] for i in data]
            results.append(data_new)
            self.list_form.reset_query()
        return results

    # 单个循环输入（用于编辑页面测试用例）
    def edit_process(self, field_attributes, **query_data):
        results = []
        self.list_form.list_button_class('新增')
        # self.switch_to_drag_iframe()
        self.switch_to_drag_iframe()  # 返回到新增页面
        for i, j in query_data.items():
            new_dict = {i: j}
            # print(new_dict)
            self.iframe_form.edit_button_class('保存')
            error_msg = self.tip_message()
            results.append(error_msg)
            self.switch_to_drag_iframe()
            self.edit_input(field_attributes, **new_dict)
        return results

    def delete_process(self, field_attributes, **query_data):
        try:
            self.list_input(field_attributes, pop_name=None, p_iframe=None, **query_data)
            self.list_form.list_button_class('查询')
            count = self.list_form.data_count()
            try:
                self.list_form.choose_row01()
            except Exception as e:
                print('没有找到数据')
                logging.error(f'没有找到数据，请检查输入数据是否正确！')
                logging.error(f'错误信息为：{e}')
            self.list_form.list_button_class('删除')
            self.new_driver.webdriver.switch_to.default_content()
            d_m = DragMessageBox(self.new_driver)
            d_m.msg_button('确定')
            self.switch_to_main_list_iframe()
            return count
        except Exception as e:
            logging.error(f"[Error] 删除流程执行失败: {e}")

    def not_delete_process(self, field_attributes, **query_data):
        try:
            self.list_input(field_attributes, pop_name=None, p_iframe=None, **query_data)
            self.list_form.list_button_class('查询')
            count = self.list_form.data_count()
            try:
                self.list_form.choose_row01()
            except Exception as e:
                logging.error(f'没有找到数据，请检查输入查询条件是否正确！')
                logging.error(f'错误信息为：{e}')
            self.list_form.list_button_class('删除')
            msg = self.tip_message()
            return msg, count
        except Exception as e:
            logging.error(f"[Error] 删除流程执行失败: {e}")

    # 舍弃
    def list_query_input(self, list_field_attributes, **query_data):
        logging.info(f'列表页数据为：{list_field_attributes}')

        # 拖拽页面到需要的字段
        def field_page():
            slider = self.list_form.slider(list_field_attributes[i][3])
            # self.new_driver.webdriver.execute_script(
            #     "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", slider)
            self.new_driver.webdriver.execute_script(
                "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
                slider)
            time.sleep(0.2)

        for i, j in query_data.items():
            logging.info(f'【{i}】字段的属性格式为：{list_field_attributes[i][1]}')
            field_page()
            logging.info(f"i = {i}")
            logging.info(f'j = {j}')
            if list_field_attributes[i][1] in {'textbox', 'datepicker', 'textarea'}:
                self.text_input(list_field_attributes[i][0], j)
            elif list_field_attributes[i][1] == 'combobox':
                self.combobox_input(list_field_attributes[i][0], j)
            elif list_field_attributes[i][1] == 'popupwindow':
                # 获取新的json
                # print(f'list_query_input方法中获取的list_field_attributes[i][4] = {list_field_attributes[i][4]}')
                popup_list_field = list_field_attributes[i][4]
                new_json = FieldAttribute_new(query_data=popup_list_field)
                new_list_field = new_json.list_field()
                logging.info(f'list_query_input方法中获取的弹出框的list_field数据为：{new_list_field}')
                logging.info(
                    f'list_query_input方法中获取的list_field_attributes[i][0]数据为：{list_field_attributes[i][0]}')
                logging.info(f'list_query_input方法中获取的**j数据为：{j}')
                self.pop_input(list_field_attributes[i][0], new_list_field, **j)
                self.switch_to_main_list_iframe()
        self.list_form.list_button_class("查询")

    # 舍弃
    def pop_input_old(self, pop_name, field_attributes, p_iframe=None, **query_data):
        logging.info(f'pop_input方法中的query_data为：{query_data}')
        logging.info(f'pop_input方法中的所有字段属性为：{field_attributes}')
        logging.info(f'pop_input方法中的弹出框ID：{pop_name}')
        self.new_driver.clear_pop(pop_name)
        self.list_form.list_pop_button(pop_name)
        self.switch_to_pop_iframe(pop_name)

        def field_page():
            slider = self.list_form.slider(field_attributes[i][3])
            # self.new_driver.webdriver.execute_script(
            #     "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", slider)
            self.new_driver.webdriver.execute_script(
                "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
                slider)
            time.sleep(0.2)

        for i, j in query_data.items():
            field_page()
            logging.info(f'【{i}】字段的输入格式为：{field_attributes[i][1]}')
            logging.info(f"i = {i}")
            logging.info(f'j = {j}')
            field_type = field_attributes[i][1]
            if field_type in {'textbox', 'datepicker', 'textarea'}:
                self.text_input(field_attributes[i][0], j)
            elif field_type == 'combobox':
                self.combobox_input(field_attributes[i][0], j)
            elif field_type == 'popupwindow':
                popup_list_field = field_attributes[i][4]
                new_list_field = FieldAttribute_new(query_data=popup_list_field).list_field()
                logging.info(f'pop方法中的else方法弹出框的list_field数据为：{new_list_field}')
                self.pop_input(field_attributes[i][0], new_list_field, pop_name, **j)
        actions = ActionChains(self.webdriver)
        actions.send_keys(Keys.RETURN).perform()
        try:
            self.list_form.choose_row01()
        except Exception as e:
            print('没有找到数据')
            logging.error(f'没有找到数据，请检查输入数据是否正确！')
            logging.error(f'错误信息为：{e}')
        # if not self.list_form.choose_row01():
        #     print('没有找到数据')
        #     logging.warning('没有找到数据')
        # else:
        #     self.list_form.choose_row01()
        self.footer_button(pop_name, '确定')
        logging.info(f'p_iframe= {p_iframe}')
        if p_iframe:
            self.switch_to_pop_iframe(p_iframe)
        # else:
        #     self.switch_to_list_iframe()
