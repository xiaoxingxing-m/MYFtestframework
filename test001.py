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


class TestScrap:
    json_path = r'JSON\JSON_page\封存设备报废\主表.json'
    json_path2 = r'JSON\JSON_page\封存设备报废\子表\设备列表.json'
    @staticmethod
    def enter_module(driver_fixture, dept_id, role, log_name=None):
        login = LoginPageNew(driver_fixture)
        login.json_login(dept_id, role, log_name)
        time.sleep(1)
        page = BasePageOperation(driver_fixture)
        page.switch_to_module_iframe('设备基础管理,封存设备报废')
        return page
    @pytest.mark.parametrize("dept_id, role,expected_results",
                             load_json(r'JSON\JSON_case\封存设备报废\登录功能权限.json'))
    def test_scrap_list_button_permission(self,login_driver_new, dept_id, role, expected_results):
        """
        不同角色登录显示不同功能按钮权限
        """
        page=self.enter_module(login_driver_new, dept_id, role)
        actual_results = page.list_button_class.buttons()
        print(f"当前角色：{role}，实际结果：{actual_results}")
        print(f"当前角色：{role}，预期结果：{expected_results}")
