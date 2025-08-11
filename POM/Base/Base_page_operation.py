import logging

from POM.Base.Base_find_element import Find
from POM.Miracle_Page.nav_tabs import NavTabs


# 基础操作
class BasePageOperation:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def factory(self):
        from Factory.Factory import MiracleFactoryNew
        factory = MiracleFactoryNew(self.webdriver)
        return factory

    '''
    main
    '''

    @property
    def main_fit(self):
        return self.factory().main_fit_object()

    @property
    def main_tabs(self):
        return self.factory().main_tabs_object()

    @property
    def iframe(self):
        return self.factory().iframe_object()

    '''
    list
    '''

    @property
    def list_form(self):
        return self.factory().main_list_object()

    @property
    def list_table(self):
        return self.factory().main_list_table_object()

    '''
    drag
    '''

    @property
    def edit_dragwindow(self):
        return self.factory().edit_drag_window_object()

    def pop_dragwindow(self, pop_id):
        return self.factory().pop_drag_window_object(pop_id)

    @property
    def button_dragwindow(self):
        return self.factory().button_drag_window_object()

    def switch_to_drag_iframe(self):
        self.webdriver.switch_to.default_content()
        edit_drag_win = self.button_dragwindow
        edit_iframe = edit_drag_win.body_frame()
        self.webdriver.switch_to.frame(edit_iframe)

    def switch_to_edit_iframe(self):
        self.webdriver.switch_to.default_content()
        edit_drag_win = self.edit_dragwindow
        edit_iframe = edit_drag_win.body_frame()
        self.webdriver.switch_to.frame(edit_iframe)

    # @time_decorator
    # 切换到弹出框页面
    def switch_to_pop_iframe(self, pop_id):
        if not pop_id:
            raise ValueError("必须传入至少一个模块名称")
        # self.new_driver.webdriver.switch_to.default_content()
        self.webdriver.switch_to.default_content()
        logging.info('已经切换回主iframe')
        logging.info(f'当前输入的pop_name为：{pop_id}')
        drag_win = self.pop_dragwindow(pop_id)
        body_frame = drag_win.body_frame()
        self.webdriver.switch_to.frame(body_frame)

    '''
    tabs_edit(右侧含有标签的编辑页)
    '''

    @property
    # 点击主表右侧标签(用于切换到右侧iframe)
    def edit_tabs(self):
        return self.factory().edit_tabs_object()

    # 切换到标签主表的右侧iframe
    def switch_to_main_tabs_iframe(self):
        right_tabs_iframe = self.edit_tabs.tab_iframe()
        self.webdriver.switch_to.frame(right_tabs_iframe)
        logging.info('已经切换到编辑页iframe')

    # 标签类型的编辑页切换按钮
    def tabs_edit_form(self, tab_name):
        return self.factory().tabs_edit_form_object(tab_name)

    #上面的优化
    @property
    def tabs_edit_form2(self):
        return self.factory().tabs_edit_form_object2()

    '''
    edit_form(右侧没有标签的编辑页)
    '''

    @property
    # 非标签类型的编辑页
    def edit_form(self):
        return self.factory().edit_form_object()

    @property
    # 主表下面的标签页
    def foot_tabs(self):
        return self.factory().foot_tabs_object()

    # 切换到主表 列表tabs类型的列表
    def switch_to_foot_tabs_iframe(self):
        right_tabs_iframe = self.foot_tabs.tab_iframe()
        self.webdriver.switch_to.frame(right_tabs_iframe)
        logging.info('已经切换到编辑页iframe')

    # 切换到主表 字段类型的列表
    def switch_to_wrapper_iframe(self, label_name):
        iframe = self.edit_form.iframe_wrapper(label_name)
        self.webdriver.switch_to.frame(iframe)

    @property
    def nav_tabs(self):
        return self.factory().nav_tabs_object()

    def switch_to_nav_iframe(self):
        nav = NavTabs(self.webdriver)
        iframe = nav.nav_tab_iframe()
        self.webdriver.switch_to.frame(iframe)

    '''
    table
    '''

    @property
    # 下拉弹出框数据（客车用）
    def drag_list_table(self):
        return self.factory().drag_table_object()

    # 下拉选择框
    @property
    def dropdown_table(self):
        return self.factory().dropdown_listtable_object()

    # 下拉树选择框
    @property
    def dropdown_treetable(self):
        return self.factory().dropdown_treetable_object()

    # 查询框table
    @property
    def query_box_table(self):
        return self.factory().query_box_table_object()

    '''
    button
    '''

    @property
    def table_button_class(self):
        return self.factory().table_button_object()
    @property
    def list_button_class(self):
        return self.factory().list_button_object()

    @property
    def edit_button_class(self):
        return self.factory().edit_button_object()

    # 按钮弹出框底部按钮
    @property
    def foot_button_class(self):
        return self.factory().foot_button_object()

    # 字段弹出框底部按钮
    def foot_button_class2(self, pop_id):
        return self.factory().foot_button_object2(pop_id)

    # 提示信息框按钮
    @property
    def msgbox_button_class(self):
        return self.factory().messagebox_button_object()

    @property
    def drg_down_button_class(self):
        return self.factory().dragwindow_down_button_object()

    '''
    input_box
    '''

    # 列表页输入框
    @property
    def query_input_class(self):
        return self.factory().query_input_box_object()

    # 非标签编辑页输入框
    @property
    def edit_input_class(self):
        return self.factory().edit_input_box_object()

    # 标签编辑页输入框
    @property
    def tab_edit_input_class(self):
        return self.factory().tab_edit_input_box_object()

    # 小弹出框按钮(弹出框：（状态变更，修改口令）)
    @property
    def table_input_class(self):
        return self.factory().table_input_box_object()

    # 工作流的输入框（输入框在下方mini-panel-body中table中的输入框）
    @property
    def drag_input_class(self):
        return self.factory().drag_input_box_object()

    '''
    其他
    '''

    @property
    def dragmsg_box(self):
        factory_instance = self.factory()
        return factory_instance.dragmsg_box_object()

    @property
    def tip_msg(self):
        return self.factory().tip_msg_object()

    '''
    切换页面操作
    '''

    # 跳转到模块
    def switch_to_module_iframe(self, *module_names):
        """
        功能：点击模块名称，跳转到其iframe
        """
        if not module_names:
            raise ValueError("必须传入至少一个模块名称")
        # self.main_fit.menu_style()
        self.webdriver.switch_to.default_content()
        logging.info('已经切换回主iframe')
        # for i in module_names:
        #     logging.info(f'当前输入的模块名称为：{i}')
        #     self.factory().main_fit_object().choose_menu_name(i)
        self.main_fit.choose_menu(*module_names)
        self.webdriver.switch_to.default_content()
        logging.info('已经切换回主iframe')
        iframe = self.main_tabs.tab_iframe()
        self.webdriver.switch_to.frame(iframe)
        logging.info(f'已经切换到{module_names}pane_iframe')

    def switch_to_list_iframe(self):
        self.webdriver.switch_to.default_content()
        logging.info('正在执行switch_to_main_list_iframe方法，已经切换回主iframe')
        iframe = self.main_tabs.tab_iframe()
        self.webdriver.switch_to.frame(iframe)

    # 提交工作流按钮
    def workflow_submit(self, button_name):
        logging.info("开始执行提交流程操作")
        # iframe = sIframeNew(self.webdriver)
        self.edit_button_class.button('流程操作')
        self.iframe.menu_button(button_name).click()

    # 工作流弹出框输入,并输入信息，有的页面没有输入内容框直接就是提交
    def workflow_input(self, button, text=None):
        self.webdriver.switch_to.default_content()
        if text:
            self.button_dragwindow.workflow_input(text)
            self.drg_down_button_class.button(button)
            msg = self.tip_message()
            return msg
        else:
            self.button_dragwindow.workflow_button(button)
            msg = self.tip_message()
            return msg

    # 删除提示
    def tip_message(self):
        # 代码中已经返回首页，所以不需要返回
        # tip_msg = TipMessage(self.new_driver)
        tip_msg = self.tip_msg
        msg = tip_msg.get_reminder_msg()
        return msg

    # 弹出框提示
    def drag_message(self, button_name=None, is_default=True):
        if is_default:
            self.webdriver.switch_to.default_content()
        if button_name:
            self.dragmsg_box.get_reminder_msg_pop_optimize(button_name)
        else:
            msg = self.dragmsg_box.get_reminder_msg_pop_optimize(button_name)
            return msg

    # def switch_to_target_page(self, target_page, p_iframe=None):
    #     """根据目标页面标识切换到指定页面"""
    #     if target_page is None:
    #         # 默认行为：返回主列表页
    #         self.switch_to_list_iframe()
    #     elif target_page == "pop":
    #         # 返回父弹窗页
    #         self.switch_to_pop_iframe(p_iframe)
    #     elif target_page == "edit":
    #         # 返回编辑页
    #         self.switch_to_edit_iframe()
    #     elif target_page == "edit_main_tabs":
    #         # 编辑页->右侧列表页
    #         self.switch_to_edit_iframe()
    #         self.switch_to_main_tabs_iframe()
    #     elif target_page == "edit_foot_tabs":
    #         # 编辑页->下方编辑页
    #         self.switch_to_edit_iframe()
    #         self.switch_to_foot_tabs_iframe()
    #     elif target_page == "edit_main_tabs_foot":
    #         # 编辑页->右侧列表页->下方编辑页
    #         self.switch_to_edit_iframe()
    #         self.switch_to_main_tabs_iframe()
    #         self.switch_to_foot_tabs_iframe()
    #     else:
    #         # 未知目标页面时使用默认行为
    #         logging.warning(f"未知的目标页面标识: {target_page}, 使用默认切换行为")
    #         self.switch_to_list_iframe()

    # 切换到目标iframe
    def switch_target_iframe(self, targets, pop_name=None, label_name=None):
        """
        示例:
        switch_iframe(["edit", "foot"])  # 切换到编辑页，然后切换到页脚标签页
        switch_iframe(["pop"], p_iframe="parent_id")  # 切换到父弹窗
        """
        # 目标到方法的映射
        target_path = {
            "drag": self.switch_to_drag_iframe,
            "edit": self.switch_to_edit_iframe,  # "edit": 切换到编辑页
            "main": self.switch_to_main_tabs_iframe,  # "main": 切换到主表右侧标签页
            "foot": self.switch_to_foot_tabs_iframe,  # "foot"：切换到下面的标签页
            "pop": lambda: self.switch_to_pop_iframe(pop_name),  # 切换到弹窗（需要p_iframe参数）
            "list": self.switch_to_list_iframe,  # "list": 切换到列表页
            "wrapper": lambda: self.switch_to_wrapper_iframe(label_name),  # wrapper：切换到主表字段类型的列表
            "nav": self.switch_to_nav_iframe
        }
        # 判断输入的格式是否正确
        if not targets or not isinstance(targets, list):
            logging.warning("请输入需要切换的目标iframe")
            raise ValueError("请输入需要切换的目标iframe")

        # 执行切换
        for target in targets:
            if target not in target_path:
                logging.warning(f"{target}是无效的目标列表")
                raise ValueError(f"{target}是无效的目标列表")
            try:
                # 特殊处理pop目标需要p_iframe的情况
                if target == "pop" and pop_name is None:
                    logging.error("切换pop弹窗需要提供p_iframe参数")
                    raise ValueError("切换pop弹窗需要提供p_iframe参数")

                # 执行切换方法
                target_path[target]()
                logging.info(f"成功切换到: {target}")
                # print(f"成功切换到: 【{target}】iframe")
            except Exception as e:
                logging.error(f"切换目标 {target} 失败: {str(e)}")
                raise '切换页面失败'
