import logging
import time

from POM.Base.Base_find_element import Find

'''
normalize-space()
[translate(normalize-space(), " ", "") = "{button_name}"]
'''


# 基础操作
class BasePageOperation:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def factory(self):
        from Factory.Factory import NetFactory
        factory = NetFactory(self.webdriver)
        return factory

    @property
    def msg_form(self):
        return self.factory().msg_object()

    @property
    def log_form(self):
        return self.factory().log_form_object()

    @property
    def dashboard(self):
        return self.factory().dashboard_object()

    @property
    def open_sidebar(self):
        return self.factory().OpenSidebar_object()

    @property
    def main_list_object(self):
        return self.factory().main_list_object()

    @property
    def right_unit_query(self):
        return self.factory().right_unit_tree_query_box_object()

    # 有bug
    @property
    def right_tree_data(self):
        return self.factory().right_unit_tree_data_object()

    @property
    def right_list_page(self):
        return self.factory().right_list_page_object()

    @property
    def right_list_data(self):
        return self.factory().right_list_data_object()

    # 右侧列表下面的子表-基本信息
    @property
    def pane_basic(self):
        return self.factory().pane_basic_object()

    @property
    def tab_panel_page(self):
        return self.factory().tab_panel_page_object()

    @property
    def tab_panel_data(self):
        return self.factory().tab_panel_data_object()

    # 弹出框（新增弹出框，按钮弹出框，提示弹出框）
    @property
    def pop_form(self):
        return self.factory().pop_form_object()

    # 编辑页
    @property
    def edit_page(self):
        return self.factory().edit_page_object()

    # 下拉列表
    @property
    def popper_list(self):
        return self.factory().popper_list_object()

    # 下拉树
    @property
    def popper_tree(self):
        return self.factory().popper_tree_object()

    # 编辑页下面的列表页
    @property
    def popup_list(self):
        return self.factory().popup_list_object()

    '''
    切换页面操作
    '''

    # 登录系统
    def log_erms(self, username, password):
        self.log_form.login(username, password)
        print(self.msg_form.msg_text())
        while True:
            if self.msg_form.msg_text() == '验证码错误':
                self.webdriver.refresh()
                self.log_form.login(username, password)
                # print("验证码失败，继续循环...")
                # 这里可以添加其他处理逻辑，比如重新获取验证码或提示用户
            else:
                print("验证码成功")
                break  # 如果不是'验证码失败'，则退出循环
        if self.msg_form.msg_text() == '用户名或密码错误':
            raise Exception("用户名或密码错误")
        self.webdriver.switch_to.default_content()
        self.dashboard.erms()
        self.dashboard.erms_02()
        time.sleep(0.2)
        self.webdriver.switch_to.window(self.webdriver.window_handles[1])

    # 跳转到相应的模块
    def change_module(self, name):
        name_new = name.split(',')
        # print(name_new)
        for i in name_new:
            # print(f'i={i}')
            self.open_sidebar.module(i)
            time.sleep(0.2)

    # 左侧单位树查询框
    def input_func(self, name):
        self.right_unit_query.send_keys(name)

    # 左侧单位树选择数据
    def choose_tree(self, text):
        text_list = text.split(',')
        logging.info(f'转换后的列表为： {text_list}')
        logging.info(f'转换后的列表长度为：{len(text_list)}')
        if len(text_list) == 1:
            logging.info('正在执行直接选择文本功能')
            self.right_tree_data.tree_choose(text)
        else:
            logging.info('正在执行点击展开功能')
            for i in text_list[:-1]:
                self.right_tree_data.tree_node_button(i)
            self.right_tree_data.tree_choose(text_list[-1])
    #
    #
    # 获取列表所有数据（先翻页，后加载数据）
    def get_all_data(self):
        a = self.right_list_page.el_pager()
        all_data = []
        c = self.right_list_data.get_list_data()
        all_data.append(c)
        for i in range(a - 1):
            self.right_list_page.btn_next('下一页')
            e = self.right_list_data.get_list_data()
            all_data.append(e)
        new = []
        for i in all_data:
            for c in i:
                new.append(c)
        # print(new)
        return new
