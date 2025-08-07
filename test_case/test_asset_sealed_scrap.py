import time

import pytest

from POM.Base.Base_assertion import Assertion
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation import EditPage
from POM.Base.list_page_operation import QueryPage
from POM.Miracle_Page.log import LoginPageNew
from POM.project.BaseUser import User
from commons.utils import load_json, connect_oracle, find_user
from conftest import login_driver_new

'''
'设备基础管理,封存设备报废'
'''

@pytest.mark.parametrize("dept_id, role,expected_results",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\封存设备报废\登录功能权限.json'))
def test_scrap_list_button_permission(login_driver_new, dept_id, role, expected_results):
    """
    不同角色登录显示不同功能按钮权限
    """
    login = LoginPageNew(login_driver_new)
    print(f"当前角色：{role}")
    print(f"当前部门：{dept_id}")
    login.json_login(dept_id, role)
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    actual_results = page.list_form.list_button_text()
    print(f"当前角色：{role}，实际结果：{actual_results}")
    print(f"当前角色：{role}，预期结果：{expected_results}")
    login.log_out()
    assert expected_results == actual_results


@pytest.mark.parametrize("dept_id, role,expected_results_sql",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\封存设备报废\登录列表数据权限.json'))
def test_year_plan_list_data_permission(login_driver_new, dept_id, role, expected_results_sql):
    """
    功能：不同角色登录显示不同的列表数据
    """
    login = LoginPageNew(login_driver_new)
    login.json_login(dept_id, role)
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    page.list_form.load_data()
    actual_results = page.list_form.get_list_data()
    data_new = [i[2:] for i in actual_results]
    # print(f"当前角色：{role}，实际结果：{data_new}")
    sql  = r'D:\pycharm\MYFtestframework\assertion_sql\封存设备报废\封存设备报废sql.txt'
    expected_result = Assertion.list_assertion(sql,**expected_results_sql)
    # print(f"当前角色：{role}，预期结果：{expected_result}")
    for list1, list2 in zip(sorted(expected_result, key=str), sorted(data_new, key=str)):
        if len(list1) != len(list2):
            print(f"  ❌ 长度不匹配: {len(list1)} vs {len(list2)}")
        else:
            assert list1 == list2


@pytest.mark.parametrize("case,case2",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\封存设备报废\主表列表页查询条件用例.json'))
def test_scrap_list_query(login_driver_new, case, case2):
    """
    功能：列表页查询条件·······················
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    actual_results = query_page.list_process(['list'], **case)
    print(f'页面上显示的实际结果是：{actual_results}')
    sql = r'D:\pycharm\MYFtestframework\assertion_sql\封存设备报废\封存设备报废sql.txt'
    expected_results = Assertion.query_assertion(sql, **case2)
    print(f'数据库查询出来的预期结果是：{expected_results}')
    for list1, list2 in zip(expected_results, actual_results):
        if len(list1) != len(list2):
            print(f"  ❌ 长度不匹配: {len(list1)} vs {len(list2)}")
        else:
            assert sorted(list1) == sorted(list2)


@pytest.mark.parametrize("expected_results",
                         [
                        ['报废类型', '申请类型', '报废日期', '申请时间', '申请人', '审批状态', '报废原因', '申请部门', '申请分公司']
                         ])
def test_scrap_edit_fields(login_driver_new, expected_results):
    """
    编辑页校验字段用例
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    time.sleep(1)
    actual_results = page.edit_form.edit_fields()
    print(f'新增页面所有的实际字段为:{actual_results}')
    print(f'新增页面所有的预期字段为:{expected_results}')
    assert expected_results == actual_results


@pytest.mark.parametrize("case",
                         [({'报废类型': '正常报废设备',
                            '报废日期': '2025-06-12 0810',
                            '申请时间': '2025-06-12 071010',
                            '报废原因': '主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十'}),
                          ({'报废类型': '非正常报废设备',
                            '报废原因': '主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十'}),
                          ])
def test_scrap_edit(login_driver_new, case):
    """
    主表编辑功能
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    #获取登陆人名字
    log_name = find_user("040S", "分公司设备管理员")
    user_name = User.user_name(log_name)
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    count = page.list_form.data_count()
    print(f'保存前的数据总数：{count}')
    time.sleep(0.2)
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    read_field = edit_page.get_only_read_text('申请类型','申请人','审批状态','申请部门','申请分公司')
    assert '报废' == read_field['申请类型']
    assert user_name == read_field['申请人']
    assert '待提交' == read_field['审批状态']
    assert '分公司设备管理级' == read_field['申请部门']
    assert '包头分公司' == read_field['申请分公司']
    edit_page.edit_input(**case)
    page.iframe.edit_button('保存')
    msg = page.tip_message()
    assert '已保存' == msg
    # 因为获取msg已经返回主页面，需要先返回弹出框，然后关闭页面
    page.switch_to_edit_iframe()
    page.iframe.edit_button('关闭')
    page.switch_to_list_iframe()
    page.list_form.list_button('查询')
    count_new = page.list_form.data_count()
    print(f'保存后的数据总数：{count_new}')
    assert count_new - count == 1

@pytest.mark.parametrize("case",
                         [({'报废类型': '正常报废设备',
                            '报废日期': '2025-06-12 0810',
                            '申请时间': '2025-06-12 771010',
                            '报废原因': '主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十'})
                          ])
def test_scrap_edit_error(login_driver_new, case):
    """
    主表编辑填写错误的时间格式用例
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    # 获取登陆人名字
    log_name = find_user("040S", "分公司设备管理员")
    user_name = User.user_name(log_name)
    print(user_name)
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    count = page.list_form.data_count()
    print(f'保存前的数据总数：{count}')
    time.sleep(0.2)
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(**case)
    page.iframe.edit_button('保存')
    error_msg = page.tip_message()
    print(error_msg)
    assert '申请时间: 请正确录入' == error_msg

@pytest.mark.parametrize('case,expected_results',
                         [(
                                 {'报废类型': '正常报废设备',
                                  '报废原因': '因设备陈旧、技术性能低，无利用改造价值的'},
                                 ['报废类型: 不能为空', '报废原因: 不能为空']
                         )])
def test_scrap_edit_required(login_driver_new, case, expected_results):
    """
    年度计划编辑时必填项校验用例。
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(1)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit = EditPage(login_driver_new, json_path)
    actual_results = edit.edit_process(**case)
    for expected_result, actual_result in zip(expected_results, actual_results):
        print(f'预期结果：{expected_result}')
        print(f'实际结果：{actual_result}')
        assert expected_result == actual_result


def test_scrap_list_delete_data(login_driver_new):
    """
    删除数据用例
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    count = query_page.delete_process(['list'], 审批状态='待提交')
    print(f'删除前的数据总数：{count}')
    page.switch_to_list_iframe()
    page.list_form.list_button('查询')
    count2 = page.list_form.data_count()
    print(f'删除后的数据总数：{count2}')
    assert int(count) - int(count2) == 1



def test_scrap_list_delete_data2(login_driver_new):
    """
    删除不符合条件的数据
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)

    actual_results, count = query_page.not_delete_process(['list'],审批状态='已提交')
    page.switch_to_list_iframe()
    page.list_form.list_button('查询')
    count2 = page.list_form.data_count()
    print(f'删除前数据总数为：{count}')
    print(f'删除后数据总数为：{count2}')
    print(f'实际提示信息为：{actual_results}')
    assert '只能删除审批状态为待提交的记录！' == actual_results
    assert count == count2

@pytest.mark.parametrize("case,expected_results",
                         [
                             ({'审批状态': '待提交'}, ['查询', '新增', '查看', '删除', '批量新增']),
                          ({'审批状态': '已提交'}, ['查询', '新增', '查看', '删除'])
                         ])
def test_year_plan_sublist_button_permission(login_driver_new, case, expected_results):
    """
    功能：子表按钮权限
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'],**case)
    page.list_form.list_button('查询')
    page.list_form.list_button('查看')
    page.switch_to_edit_iframe()
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    actual_results = page.list_form.list_button_text()
    print(f'实际结果：{actual_results}')
    print(f'预期结果：{expected_results}')
    assert expected_results == actual_results


@pytest.mark.parametrize("case,case2",
                         load_json(
                             r'D:\pycharm\MYFtestframework\JSON\JSON_case\封存设备报废\子表\子表列表页查询条件用例.json'))
def test_scrap_sublist_list_query(login_driver_new, case, case2):
    """
    子表列表的查询功能。
    bug：无法按照【设备编号】【操作工】【维修工】查询到数据
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'],报废日期='2025-06-12 08:10')
    page.list_form.list_button('查询')
    page.list_form.list_button('查看')
    page.switch_to_edit_iframe()
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    json_path2 = r'D:\pycharm\MYFtestframework\JSON\JSON_page2\封存设备报废\子表\设备列表.json'
    query_page2 = QueryPage(login_driver_new, json_path2)
    actual_results = query_page2.list_process(['list','foot'],**case)
    print(f'页面上显示的实际结果是：{actual_results}')
    sql = r'D:\pycharm\MYFtestframework\assertion_sql\封存设备报废\子表设备列表sql.txt'
    expected_results = Assertion.query_assertion(sql, **case2)
    print(f'数据库查询出来的预期结果是：{expected_results}')
    for i, j in zip(expected_results,actual_results):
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


def test_scrap_edit_sublist_edit_fields(login_driver_new):
    """
    功能：子表新增明细--编辑页所有字段是否符合需求
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(报废类型='正常报废设备',
                         报废原因='主要结构和部件损坏严重无法修复或修复费用超过设备原值百分之八十')
    page.iframe.edit_button('保存')
    time.sleep(1)
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    page.list_form.list_button_new('新增', pic=True)
    time.sleep(1)
    # # 切换到子表的新增页面
    page.switch_to_edit_iframe()
    expected_results = ['设备编号', '设备名称', '规格型号', '设备类型', '设备状态', '使用状态', '固资编号', '固资原值',
                        '使用年月', '报废日期', '所属分公司', '使用分公司', '所处车间', '所处班组', '所处具体位置',
                        '操作工', '维修工', '备注']
    actual_results = page.edit_form.edit_fields()
    print(f'页面显示的实际字段为{actual_results}')
    assert expected_results == actual_results

def test_scrap_edit_sublist_asset(login_driver_new):
    """
    功能：子表新增明细--设备弹出框数据校验
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 审批状态='待提交', 申请时间='2025-06-11')
    page.list_form.list_button('查询')
    page.list_form.list_button('查看')
    page.switch_to_edit_iframe()
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    page.list_form.list_button_new('新增', pic=True)
    # 切换到子表的新增页面
    page.switch_to_drag_iframe()
    json_path2 = r'D:\pycharm\MYFtestframework\JSON\JSON_page2\封存设备报废\子表\设备列表.json'
    edit_page2 = EditPage(login_driver_new, json_path2)
    field_id = edit_page2.data['设备编号']['ID']
    page.edit_form.edit_pop_button(field_id)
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


def test_scrap_edit_sublist_add(login_driver_new):
    """
    功能：子表新增明细--编辑页新增保存，并且校验所有【只读字段】数据内容是否符合需求
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(报废类型='正常报废设备', 报废原因='因设备陈旧、技术性能低，无利用改造价值的')
    page.iframe.edit_button('保存')
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    count = page.list_form.data_count()
    print(f'保存前的数据总数：{count}')
    page.list_form.list_button_new('新增', pic=True)
    # 切换到子表的新增页面
    page.switch_to_edit_iframe()
    json_path2 = r'D:\pycharm\MYFtestframework\JSON\JSON_page2\封存设备报废\子表\设备列表.json'
    edit_page2 = EditPage(login_driver_new, json_path2)
    edit_page2.edit_input(设备编号={'设备编号': '724040006BT'})
    page.iframe.edit_button('保存')
    list_01 = '设备名称', '规格型号', '设备类型', '设备状态', '使用状态', '固资编号', '固资原值', '使用年月', '报废日期', '所属分公司', '使用分公司', '所处车间', '所处班组', '所处具体位置', '操作工', '维修工'
    actual_results = edit_page2.get_only_read_text(*list_01)
    expected_results = {'设备名称': '交叉杆探伤机', '规格型号': 'CDW-2000', '设备类型': 'A', '设备状态': '封存',
                        '使用状态': '未开机', '固资编号': '170000000763', '固资原值': '24.8', '使用年月': '2013-09-01',
                        '报废日期': '', '所属分公司': '包头分公司', '使用分公司': '包头分公司', '所处车间': '段修车间',
                        '所处班组': '探伤组', '所处具体位置': '调车机库',
                        '操作工': '徐潇, 于良, 周呈飞, 王再辉, 张正龙02', '维修工': '高宏宇, 郝广龙'}
    assert expected_results == actual_results
    page.iframe.edit_button('关闭')
    page.switch_to_edit_iframe()
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    page.list_form.list_button_new('查询')
    count2 = page.list_form.data_count()
    print(f'保存后的数据总数：{count2}')
    assert count2 - count == 1


def test_scrap_edit_workflow(login_driver_new):
    """
    功能：提交本人的工作流
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    page.list_form.list_button('新增')
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(报废类型='正常报废设备', 报废原因='因设备陈旧、技术性能低，无利用改造价值的')
    page.iframe.edit_button('保存')
    page.foot_tabs.click_tabs('设备列表')
    page.switch_to_foot_tabs_iframe()
    count = page.list_form.data_count()
    print(f'保存前的数据总数：{count}')
    page.list_form.list_button_new('新增', pic=True)
    # 切换到子表的新增页面
    page.switch_to_edit_iframe()
    json_path2 = r'D:\pycharm\MYFtestframework\JSON\JSON_page2\封存设备报废\子表\设备列表.json'
    edit_page2 = EditPage(login_driver_new, json_path2)
    edit_page2.edit_input(设备编号={'设备名称': '风动架车机'})
    page.iframe.edit_button('保存')
    page.iframe.edit_button('关闭')
    # 返回到主表，提交工作流
    page.switch_to_edit_iframe()
    # 提交工作流操作
    page.edit_form.submit_workflow('提交')
    # 先返回主页面
    login_driver_new.switch_to.default_content()
    page.button_dragwindow.workflow_input('同意提交')
    page.button_dragwindow.workflow_button('提交')
    time.sleep(1)
    msg = page.tip_message()
    print(f'实际获取到的提示信息为：{msg}')
    expected_results = '任务已处理,流程当前到达:公司设备专职【国能铁路装备有限责任公司:周元哲,国能铁路装备有限责任公司:胡志伟,国能铁路装备有限责任公司:高建,国能铁路装备有限责任公司:呼叫中心使用】'
    assert expected_results == msg



def test_scrap_edit_workflow2(login_driver_new):
    """
    功能：提交别人的工作流
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("040S", "分公司设备管理员",'liujinxiu')
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 申请人={'登录名':'梁建桐'}, 审批状态='待提交')
    page.list_form.list_button('查询')
    page.list_form.list_button('查看')
    page.switch_to_edit_iframe()
    page.edit_form.submit_workflow('提交')
    login_driver_new.switch_to.default_content()
    msg = page.dragmsg_box.get_reminder_msg_pop_optimize()
    print(f'实际获取到的提示信息为：{msg}')
    page.drag_message('确定')
    login_driver_new.switch_to.default_content()
    page.button_dragwindow.workflow_input('同意提交')
    page.button_dragwindow.workflow_button('提交')
    msg = page.tip_message()
    print(f'实际获取到的提示信息为：{msg}')
    expected_results ='任务已处理,流程当前到达:公司设备专职【国能铁路装备有限责任公司:周元哲,国能铁路装备有限责任公司:胡志伟,国能铁路装备有限责任公司:高建,国能铁路装备有限责任公司:呼叫中心使用】'
    assert expected_results == msg

def test_scrap_edit_workflow3(login_driver_new):
    """
    功能：驳回工作流，并校验状态
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("00101", "装备公司设备工程部")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 申请人={'登录名':'liujinxiu'},审批状态='已提交')
    page.list_form.list_button('查询')
    page.list_form.list_button('查看')
    page.switch_to_edit_iframe()
    page.edit_form.submit_workflow('退回')
    time.sleep(0.5)
    login_driver_new.switch_to.default_content()
    page.button_dragwindow.workflow_input('退回，不同意')
    page.button_dragwindow.workflow_button('退回')
    msg = page.tip_message()
    print(f'实际获取到的提示信息为：{msg}')
    assert '任务已处理,流程当前到达:分公司设备专职【包头分公司:刘锦秀】' == msg
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    mag2 = edit_page.get_only_read_text('审批状态')
    print(f'实际获取到的审批状态为：{mag2}')
    assert '已驳回'==mag2['审批状态']


def test_scrap_edit_workflow4(login_driver_new):
    """
    功能：结束工作流，并校验状态
    """
    login = LoginPageNew(login_driver_new)
    login.json_login("00101", "装备公司设备工程部")
    time.sleep(0.5)
    page = BasePageOperation(login_driver_new)
    page.switch_to_module_iframe('设备基础管理,封存设备报废')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 申请人={'登录名': 'liujinxiu'}, 审批状态='已提交')
    page.list_form.list_button('查询')
    page.list_form.list_button('查看')
    page.switch_to_edit_iframe()
    page.workflow_submit('提交')
    page.workflow_input('同意提交', '提交')
    msg = page.tip_message()
    print(f'实际获取到的提示信息为：{msg}')
    assert '流程结束' == msg
    page.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit_page = EditPage(login_driver_new, json_path)
    mag2 = edit_page.get_only_read_text('审批状态')
    print(f'实际获取到的审批状态为：{mag2}')
    assert '已通过' == mag2['审批状态']


