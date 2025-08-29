import time

import allure
from selenium.webdriver import ActionChains

from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation2 import EditPageNew
from POM.Base.query_page_operation2 import QueryPageNew
from POM.Miracle_Page.log import LoginPageNew

'''
@allure.epic("生产设备总台账")

@allure.feature("列表页")
@allure.story("权限")
@allure.title("验证角色：【{role}】登录显示的【功能按钮】")
@allure.title("验证角色：【{role}】登录显示的【列表数据】")
@allure.title("验证”{case}“设备在该模块【列表页】数据关联是否正确")
@allure.title("编辑页字段核对")

@allure.story("查询功能")
@allure.title("【生产设备总台账】列表页，按照查询条件进行数据查询")

@allure.story("功能按钮-【封存设备报废】")
@allure.title("【封存设备报废】弹出框【按钮权限】")
@allure.title("【封存设备报废】功能按钮(无权限人员点击按钮)")
'''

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


@allure.epic("生产设备总台账")
class TestAsset:
    json_path = r'JSON\JSON_page\设备基础管理\生产设备总账.json'
    json_path2 = r'JSON\JSON_page\配件更换记录\配件更换记录.json'
    user_name = None
    @staticmethod
    def enter_module(driver_fixture, dept_id, role, log_name=None):
        login = LoginPageNew(driver_fixture)
        TestAsset.user_name = login.json_login(dept_id, role, log_name)
        time.sleep(1)
        page = BasePageOperation(driver_fixture)
        page.switch_to_module_iframe('设备基础管理,设备台账,生产设备总台账')
        return page

    # @allure.feature("子表【作业记录】-【加注机油记录】")
    # @allure.story("权限")
    # @allure.title("验证”{case}“设备在该模块中【列表页】数据关联是否正确")
    # @pytest.mark.parametrize('case', [
    #     ['015990002CZ'],
    #     ['018050002CZ'],
    #     ['018050001CZ']])
    def test_subtable_WoRhby_permission(self, login_driver_new):
        page = self.enter_module(login_driver_new, "050S", "沧州分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestAsset.json_path)
        query_page.list_input(['list'], 设备编号='015990002CZ')
        page.list_button_class.button('查询')
        element = page.list_table.row01_element()
        # 创建 ActionChains 实例并执行双击操作
        actions = ActionChains(login_driver_new)
        actions.double_click(element).perform()
        page.switch_to_drag_iframe()
        #获取修改前的列表页数据数量
        page.edit_tabs.click_tabs('设备变更记录')
        page.switch_to_main_tabs_iframe()
        page.foot_tabs.click_tabs('设备变更记录')
        page.switch_to_foot_tabs_iframe()
        count_old = page.list_form.data_count()
        print('修改前的数量:',count_old)
        #返回编辑页进行数据修改
        page.switch_to_drag_iframe()
        page.edit_tabs.click_tabs('编辑')
        edit_page = EditPageNew(login_driver_new, self.json_path, '编辑')
        fields_before = edit_page.get_only_read_text('设备类型', '管理类型', '使用分公司', '所处车间', '所处班组', '维修班组',
                                           '操作工', '维修工', '所处具体位置', '备注')
        print('变更前字段值:',fields_before)
        case1 = {'设备类型': 'A',
                 '管理类型': '机车检修设备',
                 '使用分公司': '包头分公司',
                 '所处车间': '动检车间',
                 '所处班组': '设备维修组',
                 '维修班组': '沧州天车维修班组,沧州叉车维修班组',
                 '操作工': {'登录名': '韩世荣'},
                 '维修工': {'登录名': 'gaofengxiang'},
                 '所处具体位置': '测试数据1',
                 '备注': '备注1'
                 }
        case2 = {'设备类型': 'B',
                 '管理类型': '货车检修设备',
                 '使用分公司': '沧州分公司',
                 '所处车间': '段修车间',
                 '所处班组': '轮轴一组',
                 '维修班组': '沧州天车维修班组,沧州叉车维修班组',
                 '操作工': {'登录名': 'Zhangyongxin'},
                 '维修工': {'登录名': 'zhanglong'},
                 '所处具体位置': '测试数据2',
                 '备注': '备注2'
                 }
        if fields_before['设备类型'] == 'A':
            case = case2
        else:
            case = case1
        edit_page.edit_input(is_drag=True, **case)
        page.edit_button_class.button('保存')
        fields_after = edit_page.get_only_read_text('设备类型', '管理类型', '使用分公司', '所处车间', '所处班组', '维修班组',
                                           '操作工', '维修工', '所处具体位置', '备注')
        print('变更后字段值:',fields_after)
        msg = page.tip_message()
        print('保存后的提示信息:',msg)
        assert '已保存' == msg
        page.switch_to_drag_iframe()
        page.edit_tabs.click_tabs('设备变更记录')
        page.switch_to_main_tabs_iframe()
        page.foot_tabs.click_tabs('设备变更记录')
        page.switch_to_foot_tabs_iframe()
        count_new = page.list_form.data_count()
        print('修改后的数量:', count_new)
        assert count_new == count_old + 10
        actual_results =page.list_form.get_list_data()
        actual_result = [{'变更项': i[2], '变更前值': i[3], '变更后值': i[4], '变更人': i[5]} for i in actual_results[0:10]]
        print('优化后的结果:',actual_result)
        for i in actual_result:
            assert fields_before[i['变更项']]==i['变更前值']
            assert fields_after[i['变更项']]==i['变更后值']
            assert i['变更人']==TestAsset.user_name





        # 切换到右侧编辑页
        # page.edit_tabs.click_tabs('设备变更记录')
        # page.switch_to_main_tabs_iframe()
        # page.foot_tabs.click_tabs('设备变更记录')
        # page.switch_to_foot_tabs_iframe()
        # actual_results = page.list_form.data_count()
        # print('页面显示的实际结果是：',actual_results)
        # sql = "select * from ast_assettrans where tran_stype = '设备台账变更' and asset_id =:asset_id order by create_date desc, asset_id"
        # a = Asset(case[0])
        # u_id = a.get_asset_info()['Uid']
        # parameterization= {'asset_id': u_id}
        # expected_results=Assertion.assertion_count(sql, parameterization=parameterization, is_sql_path=False)
        # print('数据库查询的预期结果是：',expected_results)
        # assert actual_results== expected_results
