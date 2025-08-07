import time
import pytest
from selenium.webdriver import ActionChains

from selenium.webdriver.common.actions.action_builder import ActionBuilder
from POM.Base.Base_assertion import Assertion
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation import EditPage
from POM.Base.list_page_operation import QueryPage
from POM.Miracle_Page.log import LoginPageNew
from POM.project.BaseAsset import Asset
from POM.project.BaseUser import User
from commons.utils import load_json, connect_oracle, find_user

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


class TestWoXj:
    q_json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page\巡检工单\巡检工单.json'
    e_json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page\巡检工单\巡检工单_编辑页.json'

    @staticmethod
    def enter_module(driver_fixture, dept_id, role, log_name=None):
        login = LoginPageNew(driver_fixture)
        login.json_login(dept_id, role, log_name)
        time.sleep(1)
        page = BasePageOperation(driver_fixture)
        page.switch_to_module_iframe('设备日常管理,设备巡检工单')
        return page

    # @pytest.mark.parametrize("case,asset_uid",
    #                          [({'实际巡检人': {"登录名": '=陈建清'}, '设备编号': {"设备编号": '791990006YL'}},
    #                           'D4BA8E38397250AFE0532A5B10AC0EDB'),
    #                          ({'实际巡检人': {"登录名": '=陈建清'}, '设备编号': {"设备编号": '266060001SX'}},
    #                           'E941AE1D523190B6E055C735AE381A3E')]
    #                          )
    def test_scrap_edit(self, login_driver_new):
        """
        主表编辑功能
        选择的设备 巡检周期为一天的
        """
        page = self.enter_module(login_driver_new, '0605004', '维修工')
        # count = page.list_form.data_count()
        time.sleep(0.2)
        print(page.list_button.buttons())
        page.list_button.button('新增')
        page.switch_to_edit_iframe()
        print(page.edit_button.buttons())
        page.edit_button.button('保存')
        time.sleep(2)
        # page.list_form.list_button('新增')
        # page.switch_to_edit_iframe()
        # edit_page = EditPage(login_driver_new, self.e_json_path, '编辑')
        # read_field = edit_page.get_only_read_text('工单类型', '工单状态', '操作方式', '临修类型')
        # assert '巡检' == read_field['工单类型']
        # assert '待巡检' == read_field['工单状态']
        # assert '电脑端' == read_field['操作方式']
        # assert '生产外临修' == read_field['临修类型']
        # edit_page.edit_input(**case)
        # page.iframe.edit_button('保存')
        # read_field2 = edit_page.get_only_read_text('设备名称', '规格型号', '设备类型', '管理类型',
        #                                            '设备状态', '使用分公司', '所处车间', '所处班组',
        #                                            '所处具体位置',
        #                                            '维修分公司', '维修车间', '维修班组', '操作工', '维修工', '检修标准')
        # # print(f'只读字段：{read_field2}')
        # # 通过Asset类获取设备信息
        # asset_info = case['设备编号']['设备编号']
        # asset_info = Asset(asset_info).get_asset_info()
        # # 由于字段名称不同，需要重新组成字典
        #
        # # print(f'设备信息：{new_dict}')
        # for i, j in read_field2.items():
        #     assert asset_info[i] == j
        # msg = page.tip_message()
        # assert '已保存' == msg
        # # 因为获取msg已经返回主页面，需要先返回弹出框，然后关闭页面
        # page.switch_to_edit_iframe()
        # page.iframe.edit_button('关闭')
        # page.switch_to_list_iframe()
        # page.list_form.list_button('查询')
        # count_new = page.list_form.data_count()
        # assert count_new - count == 1
        # # 与数据库ast_asset_usage_status表中上一次巡检时间，下一次巡检时间是否发生变化
        # from datetime import datetime, timedelta
        # current_datetime = datetime.now() # 获取当前日期
        # current_date_str = current_datetime.strftime("%Y-%m-%d")  # 格式化为字符串用于比较
        # next_day = current_datetime + timedelta(days=1)# 计算第二天（巡检周期是一天，下一次巡检日期）
        # next_day_str = next_day.strftime("%Y-%m-%d")  # 格式化为字符串用于比较
        # sql = f"select to_char(a.lately_xj_date,'yyyy-mm-dd'),to_char(a.next_xj_date,'yyyy-mm-dd') from ast_asset_usage_status a where asset_uid = '{asset_uid}'"
        # with connect_oracle(sql) as conn:
        #     assert conn[0][0] == current_date_str
        #     assert conn[0][1] == next_day_str
