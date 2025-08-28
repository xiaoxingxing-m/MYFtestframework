import time

import allure
import pytest
from selenium.webdriver import ActionChains
from POM.Base.Base_assertion import Assertion
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation2 import EditPageNew
from POM.Base.query_page_operation2 import QueryPageNew

from POM.Miracle_Page.log import LoginPageNew
from commons.utils import load_json, connect_oracle

'''
'设备基础管理', '设备台账','生产设备总台账'
'''
@allure.epic("生产设备总台账")
class TestAsset:
    json_path = r'JSON\JSON_page\设备基础管理\生产设备总账.json'
    json_path2 = r'JSON\JSON_page\配件更换记录\配件更换记录.json'

    @staticmethod
    def enter_module(driver_fixture, dept_id, role, log_name=None):
        login = LoginPageNew(driver_fixture)
        login.json_login(dept_id, role, log_name)
        time.sleep(1)
        page = BasePageOperation(driver_fixture)
        page.switch_to_module_iframe('设备基础管理,设备台账,生产设备总台账')
        return page


    @allure.feature("列表页")
    @allure.story("权限")
    @allure.title("角色：{role}登录显示的【功能按钮】")
    @pytest.mark.parametrize("dept_id, role,expected_results",
                             load_json(r'JSON\JSON_case\生产设备总台账\登录功能权限.json'))
    def test_asset_list_button_permission(self, login_driver_new, dept_id, role, expected_results):
        page = self.enter_module(login_driver_new, dept_id, role)
        actual_results = page.list_button_class.buttons()
        assert expected_results == actual_results

    @allure.feature("列表页")
    @allure.story("权限")
    @allure.title("角色：【{role}】登录显示的【列表数据】")
    @allure.description("缺少维修工长和操作工长的用例")
    @pytest.mark.parametrize("dept_id, role,expected_results_sql",
                             load_json(
                                 r'JSON\JSON_case\生产设备总台账\登录列表数据权限.json'))
    def test_asset_list_data_permission(self, login_driver_new, dept_id, role, expected_results_sql):
        page = self.enter_module(login_driver_new, dept_id, role)
        count = page.list_form.data_count()
        actual_results = count
        print(f"当前角色：{role}，实际结果：{actual_results}")
        sql = 'select COUNT(*)  from ast_asset a where a.eq44 = 0 '
        sal_new = sql + expected_results_sql
        with connect_oracle(sql=sal_new) as conn:
            print(conn[0][0])
        print(f"当前角色：{role},预期结果{conn[0][0]}")
        assert conn[0][0] == actual_results

    @allure.feature("列表页")
    @allure.story("数据查询功能")
    @allure.title("【生产设备总台账】列表页按照查询条件进行数据查询")
    @pytest.mark.parametrize("case,case2",
                             load_json(
                                 r'JSON\JSON_case\生产设备总台账\生产设备列表页查询条件用例.json'))
    def test_year_plan_list_query(self, login_driver_new, case, case2):
        self.enter_module(login_driver_new,"040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        actual_results = query_page.list_process_counts_new(['list'], case,button=True)
        print(f'页面上显示的实际结果是：{actual_results}')
        sql = r'assertion_sql\设备台账\包头分公司设备台账'
        expected_results = Assertion.assertion_counts(sql, case2)
        print(f'数据库查询出来的预期结果是：{expected_results}')
        assert expected_results == actual_results


    @allure.feature("编辑页")
    @allure.story("权限")
    @allure.title("编辑页字段核对")
    @pytest.mark.parametrize("expected_results",
                             [
                                 ['设备编号', '设备名称', '规格型号', '设备类型', '管理类型', '单位', '检修标准',
                                  '状态修标准', '固资编号', '固资原值', '固资净值', '累计折旧', '设备状态',
                                  '设备状态变更时间', '维修分公司', '维修车间', '维修班组', '使用状态', '报废日期',
                                  '是否状态修', '父级设备', '复杂系数JF', '复杂系数DF', '制造厂家', '制造年月',
                                  '始用年月',
                                  '所属分公司', '使用分公司', '所处车间', '所处班组', '安装部位', '安装日期',
                                  '所处具体位置', '操作工', '维修工', '备注', '大修验收日期', '项修验收日期',
                                  '状态修验收日期', '改造验收日期', '小修验收日期', '运转时长']

                             ])
    def test_asset_edit_fields(self, login_driver_new, expected_results):
        page= self.enter_module(login_driver_new, "060S", "维修分公司设备管理员",'zhangwei')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        actual_results = page.tabs_edit_form2.edit_fields()
        print(f'页面显示的实际字段为：{actual_results}')
        new_a = []
        for i in actual_results:
            c = i.replace('\n', '')
            new_a.append(c)
        assert expected_results == new_a


    @allure.feature("编辑页")
    @allure.story("权限")
    @allure.title("角色：{role}显示的【功能按钮】")
    @pytest.mark.parametrize('dept_id,role,expected_results', load_json(
        r"JSON\JSON_case\生产设备总台账\不同角色编辑页功能按钮.json"))
    def test_asset_edit_buttons(self, login_driver_new, dept_id, role, expected_results):
        page = self.enter_module(login_driver_new, dept_id, role)
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        actual_results = page.edit_button_class.buttons()
        assert expected_results == actual_results


    @allure.feature("编辑页")
    @allure.story("功能-【封存设备报废】")
    @allure.title("【封存设备报废】弹出框【按钮权限】")
    def test_asset_edit_unseal1(self, login_driver_new):
        """
        功能：编辑页【封存设备报废】功能按钮
        """
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备状态='封存', 使用分公司='包头分公司')
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        page.edit_button_class.button('封存设备报废')
        page.switch_to_drag_iframe()
        actual_results = page.edit_button_class.buttons()
        expected_results = ['保存', '新增', '流程操作', '上一条', '下一条', '关闭']
        assert expected_results == actual_results

    @allure.feature("编辑页")
    @allure.story("功能-【封存设备报废】")
    @allure.title("【封存设备报废】功能按钮(无权限人员点击按钮)")
    @pytest.mark.parametrize('case,expected_results', [[{'设备状态': '在用'}, '当前设备不具备报废条件，请核实后再试！'],
                                                       [{'使用分公司': '陕西分公司'}, '您没有报废权限！']])
    def test_asset_edit_unseal2(self, login_driver_new, case, expected_results):
        """
        功能：编辑页【封存设备报废】功能按钮(异常流程)
        """
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], **case)
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        page.edit_button_class.button('封存设备报废')
        actual_results = page.tip_message()
        assert actual_results == expected_results

    @allure.feature("编辑页")
    @allure.story("功能-【封存设备报废】")
    @allure.title("【封存设备报废】页面字段核对")
    def test_asset_edit_unseal3(self, login_driver_new):
        """
        功能：编辑页【封存设备报废】功能按钮,断言页面字段和页面功能按钮
        """
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备状态='封存', 使用分公司='包头分公司')
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        page.edit_button_class.button('封存设备报废')
        page.switch_to_drag_iframe()
        expected_results1 = ['报废类型', '申请类型', '报废日期', '申请时间', '申请人', '审批状态', '报废原因',
                             '申请部门',
                             '申请分公司']
        actual_results1 = page.edit_form.edit_fields()
        assert expected_results1 == actual_results1
        actual_results = page.edit_button_class.buttons()
        expected_results = ['保存', '新增', '流程操作', '上一条', '下一条', '关闭']
        assert expected_results == actual_results


    @allure.feature("编辑页")
    @allure.story("功能-【各子表】")
    @allure.title("【{case}】子表【设备编号】【设备名称】【规格型号】【所属分公司】与主表数据关联")
    @pytest.mark.parametrize("case", ['附属设备', '更换配件记录',
                                      '设备资料', '作业记录', '验收记录', '故障记录', '合同', '设备变更记录',
                                      '操作规程及检修标准', '典型问题分析'])
    def test_asset_edit_subtables(self, login_driver_new, case):
        """
        所有子表的 编辑页字段和数据
        通过主表的编辑页获取字段的值与各个子表断言
        """
        page = self.enter_module(login_driver_new, "050S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备编号='015990002CZ')
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        # 获取当前设备的信息
        edit_page1 = EditPageNew(login_driver_new, TestAsset.json_path,tabs=True)
        expected_results = edit_page1.get_only_read_text('设备编号', '设备名称', '规格型号', '所属分公司')
        # 切换到右侧编辑页
        page.edit_tabs.click_tabs(case)
        page.switch_to_main_tabs_iframe()
        edit_page = EditPageNew(login_driver_new, TestAsset.json_path)
        actual_results = edit_page.get_only_read_text('设备编号', '设备名称', '规格型号', '所属分公司')
        assert expected_results == actual_results


    @allure.feature("子表【更换配件记录】")
    @allure.story("权限")
    @allure.title("”{case}“设备【列表数据】数据关联")
    @pytest.mark.parametrize('case,expected_results_sql', [['015990002CZ', 'FF159C1835ED401584A2D900FDD4D6CE'],
                                                           ['791020002CZ', '6399DCA8D1AD4204A2A6F087F2BA1CCA'],
                                                           ['425020031CZ', '0C00CB4F78884AC7962080A0D2DCB301']])
    def test_asset_edit_subtable_WoPtool_permission(self, login_driver_new, case, expected_results_sql):
        page = self.enter_module(login_driver_new, "050S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备编号=case)
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        # 切换到右侧编辑页
        page.edit_tabs.click_tabs('更换配件记录')
        page.switch_to_main_tabs_iframe()
        page.foot_tabs.click_tabs('更换配件记录')
        page.switch_to_foot_tabs_iframe()
        actual_results = page.list_form.data_count()
        sql = f"select count(*) from wo_ptool t where exists (select 1 from wo_workorder where istask = 0 and wo_num = t.wo_num and asset_id = '{expected_results_sql}')"
        with connect_oracle(sql=sql) as conn:
            expected_results = conn[0][0]
        assert expected_results == actual_results


    @allure.feature("子表【更换配件记录】")
    @allure.story("数据查询功能")
    @allure.title("子表【更换配件记录】列表页数据查询")
    @allure.description("由于没有重置查询按钮，需要单独些用例")
    @pytest.mark.parametrize('case,expected_results_sql', load_json(
        r'JSON\JSON_case\生产设备总台账\子表-更换配件记录查询条件用例.json'))
    def test_subtable_WoPtool_query(self, login_driver_new, case, expected_results_sql):
        """
        # case = {'工单编号': {'工单编号': 'XR202312101476', '维修类型': '小修'}, '配件名称': '润滑脂', '规格型号': '锂基3#',
        #         '计量单位': {'内容': '千克'},'使用数量':'0.3','单价':'18.8','更换日期':'2023-12-10','更换类型':"换上"}
        """
        page = self.enter_module(login_driver_new, "050S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备编号='015990002CZ')
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        # 切换到右侧编辑页
        page.edit_tabs.click_tabs('更换配件记录')
        page.switch_to_main_tabs_iframe()
        page.foot_tabs.click_tabs('更换配件记录')
        page.switch_to_foot_tabs_iframe()
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path2)
        query_page.list_input(['drag', 'main', 'foot'], **case)
        page.list_button_class.button('查询')
        actual_results = page.list_form.data_count()
        sql = "select count(*) from wo_ptool t where exists (select 1 from wo_workorder where istask = 0 and wo_num = t.wo_num and asset_id = 'FF159C1835ED401584A2D900FDD4D6CE')"
        sal_new = sql + expected_results_sql
        with connect_oracle(sql=sal_new) as conn:
            # print(conn[0][0])
            expected_results = conn[0][0]
        assert expected_results == actual_results


    @allure.feature("子表【维修记录】")
    @allure.story("权限")
    @allure.title("”{case}“设备【列表数据】数据关联")
    @pytest.mark.parametrize('case,expected_results_sql', [
        ['015990002CZ', {'asset_id': 'FF159C1835ED401584A2D900FDD4D6CE'}],
        ['791020002CZ', {'asset_id': '6399DCA8D1AD4204A2A6F087F2BA1CCA'}],
        ['425020031CZ', {'asset_id': '0C00CB4F78884AC7962080A0D2DCB301'}]])
    def test_subtable_Workorder_permission(self, login_driver_new, case, expected_results_sql):
        page = self.enter_module(login_driver_new, "050S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备编号=case)
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        # 切换到右侧编辑页
        page.edit_tabs.click_tabs('作业记录')
        page.switch_to_main_tabs_iframe()
        page.foot_tabs.click_tabs('维修记录')
        page.switch_to_foot_tabs_iframe()
        actual_results = page.list_form.get_list_data()
        actual_result = [i[2:] for i in actual_results]
        print('实际结果', actual_result)
        sql_file = r'assertion_sql\设备台账\作业记录-维修记录数据权限3sql'
        parameterization = expected_results_sql
        expected_results = Assertion.assertion_list(sql_file, parameterization=parameterization)
        print('预期结果', expected_results)
        for i, j in zip(sorted(actual_result), sorted(expected_results)):
            for i1, i2 in zip(i, j):
                assert sorted(i1) == sorted(i2)

    @allure.feature("子表【维修记录】")
    @allure.story("数据查询功能")
    @allure.title("子表【维修记录】列表页数据查询")
    @pytest.mark.parametrize('case,expected_results_sql', load_json(
        r'JSON\JSON_case\生产设备总台账\子表-更换配件记录查询条件用例.json'))
    def test_subtable_Workorder_query(self, login_driver_new, case, expected_results_sql):
        """
        case = {'工单编号': {'工单编号': 'XR202312101476', '维修类型': '小修'}, '配件名称': '润滑脂', '规格型号': '锂基3#',
                 '计量单位': {'内容': '千克'},'使用数量':'0.3','单价':'18.8','更换日期':'2023-12-10','更换类型':"换上"}
        """
        page = self.enter_module(login_driver_new, "050S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备编号='015990002CZ')
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        # 切换到右侧编辑页
        page.edit_tabs.click_tabs('更换配件记录')
        page.switch_to_main_tabs_iframe()
        page.foot_tabs.click_tabs('更换配件记录')
        page.switch_to_foot_tabs_iframe()
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path2)
        query_page.list_input(['drag', 'main', 'foot'], **case)
        page.list_button_class.button('查询')
        actual_results = page.list_form.data_count()
        sql = "select count(*) from wo_ptool t where exists (select 1 from wo_workorder where istask = 0 and wo_num = t.wo_num and asset_id = 'FF159C1835ED401584A2D900FDD4D6CE')"
        sal_new = sql + expected_results_sql
        with connect_oracle(sql=sal_new) as conn:
            expected_results = conn[0][0]
        assert expected_results == actual_results
