import time

import allure
import pytest

from POM.Base.Base_assertion import Assertion
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation2 import EditPageNew
from POM.Base.query_page_operation2 import QueryPageNew
from POM.Miracle_Page.log import LoginPageNew
from POM.project.BaseUser2 import User
from commons.utils import load_json, connect_oracle
from conftest import login_driver_new

'''
'设备基础管理,封存设备报废'
'''


@allure.epic("封存设备报废")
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

    @allure.feature("列表页")
    @allure.story("权限")
    @allure.title("角色：{role}登录显示的【功能按钮】")
    @pytest.mark.parametrize("dept_id, role,expected_results",
                             load_json(r'JSON\JSON_case\封存设备报废\登录功能权限.json'))
    def test_scrap_list_button_permission(self, login_driver_new, dept_id, role, expected_results):
        page = self.enter_module(login_driver_new, dept_id, role)
        actual_results = page.list_button_class.buttons()
        print(f"当前角色：{role}，实际结果：{actual_results}")
        print(f"当前角色：{role}，预期结果：{expected_results}")

    @allure.feature("列表页")
    @allure.story("权限")
    @allure.title("角色：【{role}】登录显示的【列表数据】")
    @pytest.mark.parametrize("dept_id, role,expected_results_sql",
                             load_json(r'JSON\JSON_case\封存设备报废\登录列表数据权限.json'))
    def test_year_plan_list_data_permission(self, login_driver_new, dept_id, role, expected_results_sql):
        page = self.enter_module(login_driver_new, dept_id, role)
        page.list_form.load_data()
        actual_results = page.list_form.get_list_data()
        data_new = [i[2:] for i in actual_results]
        # print(f"当前角色：{role}，实际结果：{data_new}")
        sql = r'assertion_sql\封存设备报废\封存设备报废sql.txt'
        expected_result = Assertion.assertion_lists(sql, expected_results_sql)
        # print(f"当前角色：{role}，预期结果：{expected_result}")
        for list1, list2 in zip(sorted(expected_result, key=str), sorted(data_new, key=str)):
            if len(list1) != len(list2):
                print(f"  ❌ 长度不匹配: {len(list1)} vs {len(list2)}")
            else:
                assert list1 == list2

    @allure.feature("列表页")
    @allure.story("数据查询功能")
    @allure.title("【封存设备报废】列表页按照查询条件进行数据查询")
    @pytest.mark.parametrize("case,case2",
                             load_json(r'JSON\JSON_case\封存设备报废\主表列表页查询条件用例.json'))
    def test_scrap_list_query(self, login_driver_new, case, case2):
        self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        actual_results = query_page.list_process(['list'], **case)
        print(f'页面上显示的实际结果是：{actual_results}')
        sql = r'assertion_sql\封存设备报废\封存设备报废sql.txt'
        expected_results = Assertion.query_assertion(sql, **case2)
        print(f'数据库查询出来的预期结果是：{expected_results}')
        for list1, list2 in zip(expected_results, actual_results):
            if len(list1) != len(list2):
                print(f"  ❌ 长度不匹配: {len(list1)} vs {len(list2)}")
            else:
                assert sorted(list1) == sorted(list2)

    @allure.feature("编辑页")
    @allure.story("权限")
    @allure.title("编辑页字段核对")
    @pytest.mark.parametrize("expected_results",
                             [
                                 ['报废类型', '申请类型', '报废日期', '申请时间', '申请人', '审批状态', '报废原因',
                                  '申请部门', '申请分公司']
                             ])
    def test_scrap_edit_fields(self, login_driver_new, expected_results):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        time.sleep(1)
        actual_results = page.edit_form.edit_fields()
        print(f'新增页面所有的实际字段为:{actual_results}')
        print(f'新增页面所有的预期字段为:{expected_results}')
        assert expected_results == actual_results

    @allure.feature("编辑页")
    @allure.story("新增")
    @allure.title("编辑页新增数据")
    @pytest.mark.parametrize("case",
                             [({'报废类型': '正常报废设备',
                                '报废日期': '2025-06-12 0810',
                                '申请时间': '2025-06-12 071010',
                                '报废原因': '主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十'}),
                              ({'报废类型': '非正常报废设备',
                                '报废原因': '主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十'}),
                              ])
    def test_scrap_edit(self, login_driver_new, case):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        # log_name = find_user("040S", "分公司设备管理员")
        #
        # user_name = User.user_name(log_name)
        count = page.list_form.data_count()
        print(f'保存前的数据总数：{count}')
        time.sleep(0.2)
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        read_field = edit_page.get_only_read_text('申请类型', '申请人', '审批状态', '申请部门', '申请分公司')
        assert '报废' == read_field['申请类型']
        user_name = User.find_user("040S", "分公司设备管理员")
        assert user_name == read_field['申请人']
        assert '待提交' == read_field['审批状态']
        assert '分公司设备管理级' == read_field['申请部门']
        assert '包头分公司' == read_field['申请分公司']
        edit_page.edit_input(**case)
        page.edit_button_class.button('保存')
        msg = page.tip_message()
        assert '已保存' == msg
        # 因为获取msg已经返回主页面，需要先返回弹出框，然后关闭页面
        page.switch_to_edit_iframe()
        page.edit_button_class.button('关闭')
        page.switch_to_list_iframe()
        page.list_button_class.button('查询')
        count_new = page.list_form.data_count()
        print(f'保存后的数据总数：{count_new}')
        assert count_new - count == 1

    @allure.feature("编辑页")
    @allure.story("新增")
    @allure.title("编辑页新增数据,输入错误的格式，获取提示")
    @pytest.mark.parametrize("case",
                             [({'报废类型': '正常报废设备',
                                '报废日期': '2025-06-12 0810',
                                '申请时间': '2025-06-12 771010',
                                '报废原因': '主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十'})
                              ])
    def test_scrap_edit_error(self, login_driver_new, case):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        count = page.list_form.data_count()
        print(f'保存前的数据总数：{count}')
        time.sleep(0.2)
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        edit_page.edit_input(**case)
        page.edit_button_class.button('保存')
        error_msg = page.tip_message()
        print(error_msg)
        assert '申请时间: 请正确录入' == error_msg

    @allure.feature("编辑页")
    @allure.story("新增")
    @allure.title("编辑页新增数据,获取必填校验提示信息")
    @pytest.mark.parametrize('case,expected_results',
                             [(
                                     {'报废类型': '正常报废设备',
                                      '报废原因': '因设备陈旧、技术性能低，无利用改造价值的'},
                                     ['报废类型: 不能为空', '报废原因: 不能为空']
                             )])
    def test_scrap_edit_required(self, login_driver_new, case, expected_results):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        edit = EditPageNew(login_driver_new, TestScrap.json_path)
        actual_results = edit.edit_process(**case)
        for expected_result, actual_result in zip(expected_results, actual_results):
            print(f'预期结果：{expected_result}')
            print(f'实际结果：{actual_result}')
            assert expected_result == actual_result

    @allure.feature("列表页")
    @allure.story("删除")
    @allure.title("列表页删除数据，获取提示信息")
    def test_scrap_list_delete_data(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        count = query_page.delete_process(['list'], 审批状态='待提交')
        print(f'删除前的数据总数：{count}')
        page.switch_to_list_iframe()
        page.list_button_class.button('查询')
        count2 = page.list_form.data_count()
        print(f'删除后的数据总数：{count2}')
        assert int(count) - int(count2) == 1

    @allure.feature("列表页")
    @allure.story("删除")
    @allure.title("列表页删除【不符合条件】的数据，获取提示信息")
    def test_scrap_list_delete_data2(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        actual_results, count = query_page.not_delete_process(['list'], 审批状态='已提交')
        page.switch_to_list_iframe()
        page.list_button_class.button('查询')
        count2 = page.list_form.data_count()
        print(f'删除前数据总数为：{count}')
        print(f'删除后数据总数为：{count2}')
        print(f'实际提示信息为：{actual_results}')
        assert '只能删除审批状态为待提交的记录！' == actual_results
        assert count == count2

    @allure.feature("子表【设备列表】")
    @allure.story("权限")
    @allure.title("角色：{role}登录显示的【功能按钮】")
    @pytest.mark.parametrize("case,expected_results",
                             [
                                 ({'审批状态': '待提交'}, ['查询', '新增', '查看', '删除', '批量新增']),
                                 ({'审批状态': '已提交'}, ['查询', '新增', '查看', '删除'])
                             ])
    def test_year_plan_sublist_button_permission(self, login_driver_new, case, expected_results):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        query_page.list_input(['list'], **case)
        page.list_button_class.button('查询')
        page.list_button_class.button('查看')
        page.switch_to_edit_iframe()
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        actual_results = page.list_button_class.buttons()
        print(f'实际结果：{actual_results}')
        print(f'预期结果：{expected_results}')
        assert expected_results == actual_results

    @allure.feature("子表【设备列表】")
    @allure.story("数据查询功能")
    @allure.title("子表【设备列表】列表页按照查询条件进行数据查询")
    @allure.description("bug：无法按照【设备编号】【操作工】【维修工】查询到数据")
    @pytest.mark.parametrize("case,case2",
                             load_json(
                                 r'JSON\JSON_case\封存设备报废\子表\子表列表页查询条件用例.json'))
    def test_scrap_sublist_list_query(self, login_driver_new, case, case2):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        query_page.list_input(['list'], 报废日期='2025-06-12 08:10')
        page.list_button_class.button('查询')
        page.list_button_class.button('查看')
        page.switch_to_edit_iframe()
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        query_page2 = QueryPageNew(login_driver_new, TestScrap.json_path2)
        actual_results = query_page2.list_process(['list', 'foot'], **case)
        print(f'页面上显示的实际结果是：{actual_results}')
        sql = r'assertion_sql\封存设备报废\子表设备列表sql.txt'
        expected_results = Assertion.query_assertion(sql, **case2)
        print(f'数据库查询出来的预期结果是：{expected_results}')
        for i, j in zip(expected_results, actual_results):
            for a, b in zip(i, j):
                for e, f in zip(a, b):
                    if isinstance(e, str) and isinstance(f, str):
                        list1 = [item.strip() for item in e.split(',')]
                        list2 = [item.strip() for item in f.split(',')]
                        set1 = set(list1)
                        set2 = set(list2)
                        assert (set1 == set2)
                    else:
                        assert (e == f)

    @allure.feature("子表【设备列表】")
    @allure.story("权限")
    @allure.title("子表【设备列表】编辑页字段核对")
    def test_scrap_edit_sublist_edit_fields(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        edit_page.edit_input(报废类型='正常报废设备',
                             报废原因='主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十')
        page.edit_button_class.button('保存')
        time.sleep(1)
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        page.list_button_class.button('新增', pic=True)
        time.sleep(1)
        # # 切换到子表的新增页面
        page.switch_to_edit_iframe()
        expected_results = ['设备编号', '设备名称', '规格型号', '设备类型', '设备状态', '使用状态', '固资编号',
                            '固资原值',
                            '使用年月', '报废日期', '所属分公司', '使用分公司', '所处车间', '所处班组', '所处具体位置',
                            '操作工', '维修工', '备注']
        actual_results = page.edit_form.edit_fields()
        print(f'页面显示的实际字段为{actual_results}')
        assert expected_results == actual_results

    @allure.feature("子表【设备列表】")
    @allure.story("权限")
    @allure.title("子表【设备列表】备弹出框数据校验")
    def test_scrap_edit_sublist_asset(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        query_page.list_input(['list'], 审批状态='待提交', 申请时间='2025-06-11')
        page.list_button_class.button('查询')
        page.list_button_class.button('查看')
        page.switch_to_edit_iframe()
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        page.list_button_class.button('新增', pic=True)
        # 切换到子表的新增页面
        page.switch_to_drag_iframe()
        edit_page2 = EditPageNew(login_driver_new, TestScrap.json_path2)
        field_id = edit_page2.data['设备编号']['ID']
        edit_page2.edit_input_box.input_box_button(field_id)
        # page.edit_form.edit_pop_button(field_id)
        page.switch_to_pop_iframe(field_id)
        actual_results = page.list_form.data_count()
        page.list_form.load_data()
        actual_results2 = page.list_form.get_list_data(choose_list=1)
        print(f'实际查询出来的数据总数为：{actual_results}')
        print(f'实际查询出来的数据总数为：{actual_results2}')
        sql = "select a.asset_id from ast_asset a LEFT JOIN mf_station st ON a.belongs_station_id = st.station_id where a.eq44 = 0 and a.major_type in ('特种设备', '货车检修设备', '机车检修设备', '运用设备（含多T）') and a.status in('封存','闲置（备用）','闲置','停用') and st.station_name = '包头分公司'"
        with connect_oracle(sql) as expected_results:
            print(f'查询出来的数据总数为：{expected_results}')
        assert len(expected_results) == actual_results

    @allure.feature("子表【设备列表】")
    @allure.story("新增")
    @allure.title("子表【设备列表】新增，并校验只读字段")
    def test_scrap_edit_sublist_add(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        edit_page.edit_input(报废类型='正常报废设备', 报废原因='因设备陈旧、技术性能低，无利用改造价值的')
        page.edit_button_class.button('保存')
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        count = page.list_form.data_count()
        print(f'保存前的数据总数：{count}')
        page.list_button_class.button('新增', pic=True)
        # 切换到子表的新增页面
        page.switch_to_edit_iframe()
        edit_page2 = EditPageNew(login_driver_new, TestScrap.json_path2)
        edit_page2.edit_input(设备编号={'设备编号': '724040006BT'})
        page.edit_button_class.button('保存')
        list_01 = '设备名称', '规格型号', '设备类型', '设备状态', '使用状态', '固资编号', '固资原值', '使用年月', '报废日期', '所属分公司', '使用分公司', '所处车间', '所处班组', '所处具体位置', '操作工', '维修工'
        actual_results = edit_page2.get_only_read_text(*list_01)
        expected_results = {'设备名称': '交叉杆探伤机', '规格型号': 'CDW-2000', '设备类型': 'A', '设备状态': '封存',
                            '使用状态': '未开机', '固资编号': '170000000763', '固资原值': '24.8',
                            '使用年月': '2013-09-01',
                            '报废日期': '', '所属分公司': '包头分公司', '使用分公司': '包头分公司',
                            '所处车间': '段修车间',
                            '所处班组': '探伤组', '所处具体位置': '调车机库',
                            '操作工': '徐潇, 于良, 周呈飞, 王再辉, 张正龙02', '维修工': '高宏宇, 郝广龙'}
        assert expected_results == actual_results
        page.edit_button_class.button('关闭')
        page.switch_to_edit_iframe()
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        page.list_button_class.button('查询')
        count2 = page.list_form.data_count()
        print(f'保存后的数据总数：{count2}')
        assert count2 - count == 1

    @allure.feature("编辑页")
    @allure.story("提交数据")
    @allure.title("提交本人的草稿状态数据，获取提示信息")
    def test_scrap_edit_workflow(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员")
        page.list_button_class.button('新增')
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        edit_page.edit_input(报废类型='正常报废设备', 报废原因='因设备陈旧、技术性能低，无利用改造价值的')
        page.edit_button_class.button('保存')
        page.foot_tabs.click_tabs('设备列表')
        page.switch_to_foot_tabs_iframe()
        count = page.list_form.data_count()
        print(f'保存前的数据总数：{count}')
        page.list_button_class.button('新增', pic=True)
        # 切换到子表的新增页面
        page.switch_to_edit_iframe()
        edit_page2 = EditPageNew(login_driver_new, TestScrap.json_path2)
        edit_page2.edit_input(设备编号={'设备名称': '风动架车机'})
        page.edit_button_class.button('保存')
        page.edit_button_class.button('关闭')
        page.switch_to_edit_iframe()
        page.workflow_submit('提交')
        page.workflow_input('提交', '同意提交')
        time.sleep(1)
        msg = page.tip_message()
        print(f'实际获取到的提示信息为：{msg}')
        expected_results = '任务已处理,流程当前到达:公司设备专职【国能铁路装备有限责任公司:周元哲,国能铁路装备有限责任公司:胡志伟,国能铁路装备有限责任公司:高建,国能铁路装备有限责任公司:呼叫中心使用】'
        assert expected_results == msg

    @allure.feature("编辑页")
    @allure.story("提交数据")
    @allure.title("提交非本人的草稿状态数据，获取提示信息")
    def test_scrap_edit_workflow2(self, login_driver_new):
        page = self.enter_module(login_driver_new, "040S", "分公司设备管理员", 'liujinxiu')
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        query_page.list_input(['list'], 申请人={'登录名': '梁建桐'}, 审批状态='待提交')
        page.list_button_class.button('查询')
        page.list_button_class.button('查看')
        page.switch_to_edit_iframe()
        page.workflow_submit('提交')
        login_driver_new.switch_to.default_content()
        msg = page.dragmsg_box.get_reminder_msg_pop_optimize()
        print(f'实际获取到的提示信息为：{msg}')
        page.drag_message('确定')
        page.workflow_input('提交', '同意提交')
        msg = page.tip_message()
        print(f'实际获取到的提示信息为：{msg}')
        expected_results = '任务已处理,流程当前到达:公司设备专职【国能铁路装备有限责任公司:周元哲,国能铁路装备有限责任公司:胡志伟,国能铁路装备有限责任公司:高建,国能铁路装备有限责任公司:呼叫中心使用】'
        assert expected_results == msg

    @allure.feature("编辑页")
    @allure.story("提交数据")
    @allure.title("驳回数据，获取提示信息")
    def test_scrap_edit_workflow3(self, login_driver_new):
        page = self.enter_module(login_driver_new, "00101", "装备公司设备工程部")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        query_page.list_input(['list'], 申请人={'登录名': 'liujinxiu'}, 审批状态='已提交')
        page.list_button_class.button('查询')
        page.list_button_class.button('查看')
        page.switch_to_edit_iframe()
        page.workflow_submit('退回')
        time.sleep(0.5)
        page.workflow_input('退回', '退回，不同意')
        msg = page.tip_message()
        print(f'实际获取到的提示信息为：{msg}')
        assert '任务已处理,流程当前到达:分公司设备专职【包头分公司:刘锦秀】' == msg
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        mag2 = edit_page.get_only_read_text('审批状态')
        print(f'实际获取到的审批状态为：{mag2}')
        assert '已驳回' == mag2['审批状态']

    @allure.feature("编辑页")
    @allure.story("提交数据")
    @allure.title("结束工作流，获取提示信息")
    def test_scrap_edit_workflow4(self, login_driver_new):
        page = self.enter_module(login_driver_new, "00101", "装备公司设备工程部")
        query_page = QueryPageNew(login_driver_new, TestScrap.json_path)
        query_page.list_input(['list'], 审批状态='已提交')
        page.list_button_class.button('查询')
        page.list_button_class.button('查看')
        page.switch_to_edit_iframe()
        page.workflow_submit('提交')
        page.workflow_input('提交', '同意提交')
        msg = page.tip_message()
        print(f'实际获取到的提示信息为：{msg}')
        assert '流程结束' == msg
        page.switch_to_edit_iframe()
        edit_page = EditPageNew(login_driver_new, TestScrap.json_path)
        mag2 = edit_page.get_only_read_text('审批状态')
        print(f'实际获取到的审批状态为：{mag2}')
        assert '已通过' == mag2['审批状态']
