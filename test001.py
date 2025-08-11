import time

import pytest
from selenium.webdriver import ActionChains

from POM.Base.Base_assertion import Assertion
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation2 import EditPageNew
from POM.Base.query_page_operation2 import QueryPageNew
from POM.Miracle_Page.log import LoginPageNew
from commons.utils import load_json, connect_oracle, connect_oracle_new

'''
断言：预期结果==实际结果（不要写反了）expected_results==actual_results  assert actual_results == expected_results
00101   装备公司设备工程部    高建
040S    分公司设备管理员      liujinxiu
0404    车间领导            吕俊亮
0403    车间设备专职         梁永鹏
0502017 操作工长            庞妍
0603006 维修工长            王鑫
0610    操作工              liujianhong，liupengda
0605004 维修工              陈建清 
# print(page.tabs_edit_form('编辑').all_input_box_properties())
page = self.enter_module(login_driver_new, dept_id, role)
'''


class TestAsset:
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\设备基础管理\生产设备总账.json'
    json_path2 = r'D:\pycharm\MYFtestframework\JSON\JSON_page\配件更换记录\配件更换记录.json'

    @staticmethod
    def enter_module(driver_fixture, dept_id, role, log_name=None):
        login = LoginPageNew(driver_fixture)
        login.json_login(dept_id, role, log_name)
        time.sleep(1)
        page = BasePageOperation(driver_fixture)
        page.switch_to_module_iframe('设备基础管理,设备台账,生产设备总台账')
        return page

    @pytest.mark.parametrize('case,expected_results_sql', [
        ['015990002CZ', {'asset_id': 'FF159C1835ED401584A2D900FDD4D6CE'}],
        ['791020002CZ', {'asset_id': '6399DCA8D1AD4204A2A6F087F2BA1CCA'}],
        ['425020031CZ', {'asset_id': '0C00CB4F78884AC7962080A0D2DCB301'}]])
    def test_asset_edit_subtable_Workorder_permission(self, login_driver_new, case, expected_results_sql):
        """
        子表【维修记录】 数据权限问题
        """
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
        sql_file = r'D:\pycharm\MYFtestframework\\assertion_sql\设备台账\作业记录-维修记录数据权限3sql'
        parameterization = expected_results_sql
        expected_results = Assertion.assertion_list(sql_file, parameterization=parameterization)
        print('预期结果', expected_results)
        for i, j in zip(sorted(actual_result), sorted(expected_results)):
            for i1, i2 in zip(i, j):
                assert sorted(i1) == sorted(i2)
