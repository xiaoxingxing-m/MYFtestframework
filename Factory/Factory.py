from POM.Miracle_Page.button import Button
from POM.Miracle_Page.drag_messagebox import DragMessageBoxOld
from POM.Miracle_Page.drag_window import DragWindowNew
from POM.Miracle_Page.edit_layout import EditLayoutNew
from POM.Miracle_Page.editform import EditFormNew
from POM.Miracle_Page.iframe import IframeNew
from POM.Miracle_Page.input_box import InputBox
from POM.Miracle_Page.listform import ListFormNew
from POM.Miracle_Page.main_fit import MainFitNew
from POM.Miracle_Page.mini_tips import TipMessageNew
from POM.Miracle_Page.nav_tabs import NavTabs
from POM.Miracle_Page.table import TableNew
from POM.Miracle_Page.tabstable import TabsTableNew
from POM.Net_page_new.DropdownList import DropdownList
from POM.Net_page_new.Login import Login
from POM.Net_page_new.dashboard import Dashboard
from POM.Net_page_new.editform import EditForm
from POM.Net_page_new.listbox import ListBox
from POM.Net_page_new.listpage import ListPage
from POM.Net_page_new.msg import Msg
from POM.Net_page_new.openSidebar import OpenSidebar
from POM.Net_page_new.popper import Popper
from POM.Net_page_new.popup import PopUp
from POM.Net_page_new.scrollbar import Scrollbar
from POM.Net_page_new.tree import Tree


# 工厂模式将对象的创建逻辑集中在一个地方，这使得代码更容易维护和修改。
# 如果需要更改对象的创建方式，只需在工厂类中进行更改，而不需要在所有使用这些对象的地方进行修改。
class MiracleFactoryNew:
    def __init__(self, webdriver):
        self.webdriver = webdriver

    '''
    main
    '''

    def main_fit_object(self):
        main_fit = MainFitNew(self.webdriver)
        return main_fit

    def main_tabs_object(self):
        a1 = self.main_fit_object().main_tabs()
        main_tabs = TabsTableNew(self.webdriver, a1)
        return main_tabs

    def main_list_object(self):
        iframe = IframeNew(self.webdriver)
        list_form = iframe.list_form()
        main_list = ListFormNew(self.webdriver, list_form)
        return main_list

    def main_list_table_object(self):
        main_list = self.main_list_object()
        content = main_list.rows_content()
        main_list_table = TableNew(self.webdriver, content)
        return main_list_table

    '''
    drag
    '''

    # 编辑页拖拽窗口
    def edit_drag_window_object(self):
        edit_drag = DragWindowNew(self.webdriver, 'edit')
        return edit_drag

    # 弹出框拖拽窗口
    def pop_drag_window_object(self, pop_id):
        pop_drag = DragWindowNew(self.webdriver, 'pop', pop_name=pop_id)
        return pop_drag

    # 按钮拖拽窗口
    def button_drag_window_object(self):
        pop_drag = DragWindowNew(self.webdriver, 'button')
        return pop_drag

    '''
    iframe
    '''

    def iframe_object(self):
        iframe = IframeNew(self.webdriver)
        return iframe

    '''
    编辑页edit_tabs
    '''

    # 主表右侧标签
    def edit_tabs_object(self):
        edit_lay = EditLayoutNew(self.webdriver)
        edit_tabs = TabsTableNew(self.webdriver, edit_lay.edit_tabs_position())
        return edit_tabs

    # 标签类型的form表单
    def tabs_edit_form_object(self, tab_name):
        self.edit_tabs_object().click_tabs(tab_name)
        edit_layout = self.edit_tabs_object().tabs_boys()
        tabs_edit_form = EditFormNew(self.webdriver, edit_layout)
        return tabs_edit_form

    def tabs_edit_form_object2(self):
        edit_layout = self.edit_tabs_object().tabs_boys()
        tabs_edit_form = EditFormNew(self.webdriver, edit_layout)
        return tabs_edit_form

    '''
    编辑页edit
    '''

    # 非标签类型的form表单
    def edit_form_object(self):
        edit_lay = EditLayoutNew(self.webdriver)
        edit_form = EditFormNew(self.webdriver, edit_lay.edit_tabs())
        return edit_form

    # 底部标签
    def foot_tabs_object(self):
        bottom_tabs = self.edit_form_object().bottom_tabs()
        foot_tabs = TabsTableNew(self.webdriver, bottom_tabs)
        return foot_tabs

    '''
    table
    '''

    # 纯table(弹出框：修改口令，修改口令弹出框)
    def table_object(self):
        table = TableNew(self.webdriver)
        return table

    # 下拉弹出框数据table
    def drag_table_object(self):
        mini_fit = self.button_drag_window_object().mini_fit()
        list_form = ListFormNew(self.webdriver, mini_fit)
        drag_table = TableNew(self.webdriver, list_form.rows_content())
        return drag_table

    # 下拉选择框table
    def dropdown_listtable_object(self):
        iframe = IframeNew(self.webdriver)
        popup = iframe.mini_popup()
        pop_table = TableNew(self.webdriver, popup)
        return pop_table

    # 下拉树选择框table
    def dropdown_treetable_object(self):
        iframe = IframeNew(self.webdriver)
        popup = iframe.mini_popup()
        list_form = ListFormNew(self.webdriver, popup)
        refresh = list_form.mini_refresh()
        pop_table = TableNew(self.webdriver, refresh)
        return pop_table

    # 查询框table
    def query_box_table_object(self):
        list_form = ListFormNew(self.webdriver)
        filter_row = list_form.filter_row_view()
        query_box_table = TableNew(self.webdriver, filter_row)
        return query_box_table

    '''
    其他
    '''

    def tip_msg_object(self):
        tip_msg = TipMessageNew(self.webdriver)
        return tip_msg

    def dragmsg_box_object(self):
        dragmsg_box = DragMessageBoxOld(self.webdriver)
        return dragmsg_box

    '''
    anv_tabs
    '''

    def nav_tabs_object(self):
        nav_tabs = NavTabs(self.webdriver)
        return nav_tabs

    '''
    button
    '''

    # 小弹出框按钮(弹出框：（状态变更，修改口令）)
    def table_button_object(self):
        table_button = self.table_object().table()
        button = Button(self.webdriver, table_button)
        return button

    # 列表页按钮
    def list_button_object(self):
        toolbar_button = self.main_list_object().toolbar_button()
        button = Button(self.webdriver, toolbar_button)
        return button

    # 编辑页按钮
    def edit_button_object(self):
        edit_button = self.iframe_object().edit_toolbar()
        button = Button(self.webdriver, edit_button)
        return button

    # 按钮弹出框，弹出框底部按钮
    def foot_button_object(self):
        foot_button = self.button_drag_window_object().panel_footer()
        button = Button(self.webdriver, foot_button)
        return button

    # 字段弹出框，底部按钮
    def foot_button_object2(self, pop_id):
        foot_button = self.pop_drag_window_object(pop_id).panel_footer()
        button = Button(self.webdriver, foot_button)
        return button

    # 提示弹出框按钮
    def messagebox_button_object(self):
        messagebox_button = self.dragmsg_box_object().messagebox_buttons()
        button = Button(self.webdriver, messagebox_button)
        return button

    # 工作流的提交按钮（按钮在下方mini-panel-body中）
    def dragwindow_down_button_object(self):
        dragwindow_button = self.button_drag_window_object().panel_body()
        button = Button(self.webdriver, dragwindow_button)
        return button

    # 下拉弹出框 上方的查询按钮
    def dragwindow_up_button_object(self):
        dragwindow_button = self.button_drag_window_object().panel_toolbar()
        button = Button(self.webdriver, dragwindow_button)
        return button

    '''
    input_box
    '''

    # 列表页输入框
    def query_input_box_object(self):
        list_input = self.query_box_table_object().table()
        input_box = InputBox(self.webdriver, list_input)
        return input_box

    # 非标签编辑页输入框
    def edit_input_box_object(self):
        edit_input = self.edit_form_object().fields_wrapper()
        input_box = InputBox(self.webdriver, edit_input)
        return input_box

    # 标签编辑页输入框
    def tab_edit_input_box_object(self):
        edit_input = self.tabs_edit_form_object2().fields_wrapper()
        input_box = InputBox(self.webdriver, edit_input)
        return input_box

    # 小弹出框按钮(弹出框：（状态变更，修改口令）)
    def table_input_box_object(self):
        table_input = self.table_object().table()
        input_box = InputBox(self.webdriver, table_input)
        return input_box

    # 工作流的输入框（输入框在下方mini-panel-body中table中的输入框）
    def drag_input_box_object(self):
        dragwindow_button = self.button_drag_window_object().panel_body()
        button = Button(self.webdriver, dragwindow_button)
        return button


class NetFactory:
    def __init__(self, new_driver):
        self.new_driver = new_driver

    '''
    实例化类（工厂类设计模式）
    '''

    # 提示信息
    def msg_object(self):
        msg = Msg(self.new_driver)
        return msg

    # 实例化登录页
    def log_form_object(self):
        log_form = Login(self.new_driver)
        return log_form

    # 登录进来后的页面
    def dashboard_object(self):
        dashboard = Dashboard(self.new_driver)
        return dashboard

    def OpenSidebar_object(self):
        open_sidebar = OpenSidebar(self.new_driver)
        return open_sidebar

    # 整个右面框（包括单位树+列表页）
    def main_list_object(self):
        container = self.OpenSidebar_object().app_main_box()
        sc = Scrollbar(self.new_driver, container)
        # main_list_sc=sc.scrollbar_box()
        return sc

    # 左侧单位树查询框
    def right_unit_tree_query_box_object(self):
        app_container = self.main_list_object().app_container()
        list_box = ListBox(self.new_driver, app_container)
        query_box = list_box.query_box()
        return query_box

    # 左侧单位树数据
    def right_unit_tree_data_object(self):
        app_container = self.main_list_object().app_container()
        list_box = ListBox(self.new_driver, app_container)
        overflow = list_box.overflow()
        sc = Scrollbar(self.new_driver, overflow)
        view = sc.view()
        tree = Tree(self.new_driver, view)
        return tree

    # 右侧列表页面（按钮，下面的标签页）
    def right_list_page_object(self):
        app_container = self.main_list_object().app_container()
        list_box = ListBox(self.new_driver, app_container)
        right = list_box.right()
        list_page = ListPage(self.new_driver, right)
        return list_page

    # 右侧列表数据页面
    def right_list_data_object(self):
        app_container = self.main_list_object().app_container()
        list_box = ListBox(self.new_driver, app_container)
        right = list_box.right()
        list_page = ListPage(self.new_driver, right)
        body_wrapper = list_page.body_wrapper()
        sc = Scrollbar(self.new_driver, body_wrapper)
        return sc

    # 右侧列表下面的子表-基本信息
    def pane_basic_object(self):
        list_page = self.right_list_page_object()
        tabs_content = list_page.tabs_content()
        sc = Scrollbar(self.new_driver, tabs_content)
        edit_form = EditForm(self.new_driver, sc.pane_basic())
        return edit_form

    # 右侧列表下面的子表(class="app-container")
    def tab_panel_object(self):
        list_page = self.right_list_page_object()
        tabs_content = list_page.tabs_content()
        sc = Scrollbar(self.new_driver, tabs_content)
        tab_panel = sc.tab_panel()
        return tab_panel

    # 右侧列表下面的子表页面
    def tab_panel_page_object(self):
        tab_panel = self.tab_panel_object()
        list_box = ListBox(self.new_driver, tab_panel)
        right = list_box.right()
        list_page = ListPage(self.new_driver, right)
        return list_page

    def tab_panel_data_object(self):
        tab_panel = self.tab_panel_object()
        list_box = ListBox(self.new_driver, tab_panel)
        right = list_box.right()
        list_page = ListPage(self.new_driver, right)
        body_wrapper = list_page.body_wrapper()
        sc = Scrollbar(self.new_driver, body_wrapper)
        return sc

    # 弹出框(编辑页，提示弹框，按钮弹出框)
    def pop_form_object(self):
        edit_form = PopUp(self.new_driver)
        return edit_form

    # 编辑页编辑from
    def edit_page_object(self):
        edit_form = self.pop_form_object()
        dialog_body = edit_form.dialog_body()
        edit_page = EditForm(self.new_driver, dialog_body)
        return edit_page

    # 下拉列表数据框
    def popper_list_object(self):
        popper = Popper(self.new_driver)
        sc = Scrollbar(self.new_driver, popper.dropdown())
        dr_list = DropdownList(self.new_driver, sc.scrollbar_wrap())
        return dr_list

    # 下拉树数据框
    def popper_tree_object(self):
        popper = Popper(self.new_driver)
        sc = Scrollbar(self.new_driver, popper.dropdown())
        dr_list = DropdownList(self.new_driver, sc.scrollbar_wrap())
        tree = Tree(self.new_driver, dr_list.listbox())
        return tree

    # 编辑页下面的列表页
    def popup_list_object(self):
        pop_form = self.pop_form_object()
        edit_form = EditForm(self.new_driver, pop_form.dialog_body())
        list_page = ListPage(self.new_driver, edit_form.el_list())
        return list_page
