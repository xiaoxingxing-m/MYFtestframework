import time

import pytest

from POM.Base.Base_assertion import Assertion
from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation import EditPage
from POM.Base.list_page_operation import QueryPage
from POM.Miracle_Page.log import LoginPageNew
from commons.utils import load_json, connect_oracle
'''
'项目管理,年计划提报'
'''


@pytest.mark.parametrize("dept_id, role,expected_results",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\登录功能权限.json'))
def test_year_plan_list_button_permission(login_driver_new, dept_id, role, expected_results):
    """
    不同角色登录显示不同功能按钮权限
    """
    login = LoginPageNew(login_driver_new)
    print(f"当前角色：{role}")
    print(f"当前部门：{dept_id}")
    login.json_login(dept_id, role)
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    actual_results = base.list_form.list_button_text()
    print(f"当前角色：{role}，实际结果：{actual_results}")
    print(f"当前角色：{role}，预期结果：{expected_results}")
    assert expected_results == actual_results
    login.log_out()


@pytest.mark.parametrize("dept_id, role,expected_results_sql",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\登录列表数据权限.json'))
def test_year_plan_list_data_permission(login_driver_new, dept_id, role, expected_results_sql):
    """
    功能：不同角色登录显示不同的列表数据
    """
    login = LoginPageNew(login_driver_new)
    login.login_optimize(dept_id, role)
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    base.list_form.load_data()
    actual_results = base.list_form.get_list_data(choose_list=2)
    # 由于format_output输出存在int类型，无法使用sorted方法
    actual_results = [str(i) for i in actual_results]
    print(f"当前角色：{role}，实际结果：{sorted(actual_results)}")
    # print(f"expected_results_sql={expected_results_sql}")
    with connect_oracle(sql=expected_results_sql) as conn:
        expected_results = [i[0] for i in conn]
    print(f"当前角色：{role},预期结果{sorted(expected_results)}")
    assert sorted(expected_results) == sorted(actual_results)
    login.log_out()


@pytest.mark.parametrize("case,case2",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\年计划列表页查询条件用例.json'))
def test_year_plan_list_query(login_driver_new, case, case2):
    """
    功能：列表页查询条件
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '维修分公司设备管理员', 'zhangwei')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    actual_results = query_page.list_process(['list'], **case)
    # print(f'页面上显示的实际结果是：{actual_results}')
    sql = r'D:\pycharm\MYFtestframework\assertion_sql\年计划\年计划sql.txt'
    expected_results = Assertion.query_assertion(sql, **case2)
    # print(f'数据库查询出来的预期结果是：{expected_results}')
    for list1, list2 in zip(expected_results, actual_results):
        if len(list1) != len(list2):
            print(f"  ❌ 长度不匹配: {len(list1)} vs {len(list2)}")
        for expected_result, actual_result in zip(sorted(list1, key=str), sorted(list2, key=str)):
            if isinstance(actual_result[6], str) and ',' in actual_result[6] and '.' in actual_result[6]:
                # 移除逗号并转换为浮点数，再转换为整数(3,000.000)
                cleaned_item = actual_result[6].replace(',', '')
                converted_item = int(float(cleaned_item))
                actual_result[6] = converted_item
                assert expected_result == actual_result


@pytest.mark.parametrize("expected_results",
                         [
                             ['年度', '计划名称', '申请公司', '计划类型', '计划状态', '计划总预算', '编制人', '备注']
                         ])
def test_year_plan_edit_fields(login_driver_new, expected_results):
    """
    编辑页校验字段用例
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '维修分公司设备管理员', 'zhangwei')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    time.sleep(1)
    actual_results = base.edit_form.edit_fields()
    # print(f'新增页面所有的实际字段为:{actual_results}')
    # print(f'新增页面所有的预期字段为:{expected_results}')
    assert expected_results == actual_results


@pytest.mark.parametrize("case",
                         [({'年度': '2025',
                            '计划名称': '测试数据-计划名称001',
                            '计划类型': '小修',
                            '备注': '自动化测试', }),
                          ({'年度': '2025',
                            '计划名称': '测试数据-计划名称001',
                            '计划类型': '一级状态修',
                            '备注': '自动化测试', })
                          ])
def test_year_plan_edit(login_driver_new, case):
    """
    年计划编辑功能
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '维修分公司设备管理员', 'zhangwei')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_text('planYear', 2025)
    count = base.list_form.data_count()
    print(f'保存前的数据总数：{count}')
    time.sleep(1)
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    time.sleep(1)
    edit_page = EditPage(login_driver_new, json_path)
    read_field = edit_page.get_only_read_text('计划状态', '编制人', '申请公司')
    assert '草稿' == read_field['计划状态']
    assert '张伟' == read_field['编制人']
    assert '陕西分公司' == read_field['申请公司']
    edit_page.edit_input(**case)
    base.iframe.edit_button('保存')
    msg = base.tip_message()
    print(msg)
    assert '已保存' == msg
    base.switch_to_edit_iframe()
    base.iframe.edit_button('关闭')
    base.switch_to_list_iframe()
    base.list_form.list_button('查询')
    count_new = base.list_form.data_count()
    print(f'保存后的数据总数：{count_new}')
    assert count_new - count == 1


@pytest.mark.parametrize('case,expected_results',
                         [(
                                 {'计划名称': '测试数据-计划名称001',
                                  '计划类型': '小修'},
                                 ['计划名称: 不能为空', '计划类型: 不能为空']
                         )])
def test_year_plan_edit_required(login_driver_new, case, expected_results):
    """
    年度计划编辑时必填项校验用例。
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '维修分公司设备管理员', 'zhangwei')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    edit = EditPage(login_driver_new, json_path)
    actual_results = edit.edit_process(计划名称='测试数据', 计划类型='小修')
    for expected_result, actual_result in zip(expected_results, actual_results):
        print(f'预期结果：{expected_result}')
        print(f'实际结果：{actual_result}')
        assert expected_result == actual_result


def test_year_plan_list_delete_data(login_driver_new):
    """
    删除数据用例
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '维修分公司设备管理员', 'zhangwei')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    count = query_page.delete_process(['list'], 计划状态='草稿', 编制人='张伟')
    print(f'删除前的数据总数：{count}')
    base.switch_to_list_iframe()
    base.list_form.list_button('查询')
    count2 = base.list_form.data_count()
    print(f'删除后的数据总数：{count2}')
    assert int(count) - count2 == 1


@pytest.mark.parametrize('case,expected_results',
                         [
                             ({'年度': '2025', '编制人': '白应德', '计划状态': "执行中", '计划类型': '小修'},
                              '该计划不符合删除条件'),
                             ({'年度': '2025', '编制人': '白应德', '计划状态': "待发布", '计划类型': '小修'},
                              '该计划不符合删除条件'),
                             ({'年度': '2025', '编制人': '牟伟', '计划状态': "草稿", '计划类型': '小修'},
                              '该计划不符合删除条件')
                         ])
def test_year_plan_list_delete_data2(login_driver_new, case, expected_results):
    """
    删除不符合条件的数据
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '维修分公司设备管理员', 'zhangwei')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    actual_results, count = query_page.not_delete_process(['list'], **case)
    base.switch_to_list_iframe()
    base.list_form.list_button('查询')
    count2 = base.list_form.data_count()
    print(f'删除前数据总数为：{count}')
    print(f'删除后数据总数为：{count2}')
    print(f'实际提示信息为：{actual_results}')
    print(f'预期提示信息为：{expected_results}')
    assert actual_results == expected_results
    assert count == count2


@pytest.mark.parametrize("case,expected_results",
                         load_json(
                             r"D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\小修功能按钮权限测试用例.json"))
def test_year_plan_sublist_button_permission(login_driver_new, case, expected_results):
    """
    功能：子表按钮权限
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], **case)
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    base.switch_to_edit_iframe()
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    actual_results = base.list_form.list_button_text()
    print(f'实际结果：{actual_results}')
    print(f'预期结果：{expected_results}')
    assert expected_results == actual_results


@pytest.mark.parametrize("case,case2",
                         load_json(
                             r'D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\年计划-子表列表页查询条件用例.json'))
def test_year_plan_sublist_list_query(login_driver_new, case, case2):
    """
    测试年计划子列表的查询功能。
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 计划名称='小修测试数据-查询测试用', 年度='2025')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    base.switch_to_edit_iframe()
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\明细\年计划明细.json'
    query_page2 = QueryPage(login_driver_new, json_path)
    actual_results = query_page2.list_process(['list', 'foot'], **case)
    # print(f'页面上显示的实际结果是：{actual_results}')
    sql = r'D:\pycharm\MYFtestframework\assertion_sql\年计划\年计划子表sql.txt'
    expected_results = Assertion.query_assertion(sql, **case2)
    # print(f'数据库查询出来的预期结果是：{expected_results}')
    # 数据查询出来的数据，需要进行转换
    for list1, list2 in zip(expected_results, actual_results):
        if len(list1) != len(list2):
            print(f"  ❌ 长度不匹配: {len(list1)} vs {len(list2)}")
        for expected_result, actual_result in zip(sorted(list1, key=str), sorted(list2, key=str)):
            assert expected_result == actual_result


@pytest.mark.parametrize("case, expected_results",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\小修所有字段用例.json')
                         )
def test_year_plan_edit_sublist_edit_fields(login_driver_new, case, expected_results):
    """
    功能：小修子表新增明细--编辑页所有字段是否符合需求
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(年度='2025', 计划名称='计划名称--小修计划', 计划类型='小修')
    base.iframe.edit_button('保存')
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    actual_results = base.edit_form.edit_fields()
    print(f'新增页面所有的实际字段为:{actual_results}')
    print(f'新增页面所有的预期字段为:{expected_results}')
    assert expected_results == actual_results


@pytest.mark.parametrize("case, expected_results",
                         load_json(r'D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\小修所有字段用例.json')
                         )
def test_year_plan_edit_sublist_asset_popup_data_check(login_driver_new, case, expected_results):
    """
    功能：小修子表新增明细--编辑页选择设备弹出框数据校验
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(年度='2025', 计划名称='计划名称--小修计划', 计划类型='小修')
    base.iframe.edit_button('保存')
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\明细\年计划明细.json'
    edit_page2 = EditPage(login_driver_new, json_path)
    field_id = edit_page2.data['设备编号']['ID']
    edit_page2.edit_page.edit_pop_button(field_id)
    base.switch_to_pop_iframe(field_id)
    actual_results = base.list_form.data_count()
    print(f'实际查询出来的数据总数为：{actual_results}')
    sql = "select a.asset_id from ast_asset a LEFT JOIN mf_station st ON a.eq11 = st.station_id where st.station_name = '陕西分公司'"
    with connect_oracle(sql) as expected_results:
        print(f'查询出来的数据总数为：{expected_results}')
    assert len(expected_results) == actual_results


def test_year_plan_edit_sublist_add(login_driver_new):
    """
    功能：小修子表新增明细--编辑页新增
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    edit_page = EditPage(login_driver_new, json_path)
    edit_page.edit_input(年度='2025', 计划名称='计划名称--小修计划', 计划类型='小修')
    base.iframe.edit_button('保存')
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    count = base.list_form.data_count()
    print(f'保存前的数据总数：{count}')

    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    edit_page2 = EditPage(login_driver_new, json_path)
    edit_page2.edit_input(备注='测试数据备注', 维修原因='周期到期',
                          设备编号={'设备编号': '361990006CZ', '单位': {'内容': '台'}, '所属分公司': '沧州分公司'},
                          计划实施时间='1月,2月', 预算='200', 现市场价='500')
    base.iframe.edit_button('保存')
    time.sleep(0.2)
    actual_results = edit_page2.get_only_read_text('使用分公司', '所属分公司', '规格型号', '所属分公司',
                                                   '占现市场价比例')
    print(f'获取到的只读字段的数据实际结果内容为：{actual_results}')
    expected_results = {'使用分公司': '沧州分公司', '所属分公司': '沧州分公司', '规格型号': 'ZX7-500S',
                        '占现市场价比例': '40'}
    print(f'预期结果内容为：{expected_results}')
    assert expected_results == actual_results
    base.iframe.edit_button('关闭')
    base.new_driver.webdriver.switch_to.default_content()
    base.switch_target_iframe(['edit', 'foot'])
    count2 = base.list_form.data_count()
    print(f'保存后的数据总数：{count2}')
    assert count2 - count == 1


@pytest.mark.parametrize('expected_results', [
    {'使用分公司': '沧州分公司', '所属分公司': '沧州分公司', '规格型号': 'ZX7-500S', '占现市场价比例': '40'}])
def test_year_plan_edit_sublist_submit(login_driver_new, expected_results):
    """
    功能：测试年计划提交功能1
    """
    # find = Find(login_driver_new)
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='草稿', 计划类型='小修', 编制人='白应德',
                          计划名称='测试数据-next', 需求数='=1')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    # page.switch_to_drag_iframe()
    base.switch_to_edit_iframe()
    edit_page = EditPage(login_driver_new, json_path)
    submit_state = edit_page.get_only_read_text('计划状态')
    print(f'提交前计划状态为：{submit_state["计划状态"]}')
    base.iframe.edit_button('审核完成')
    edit_page.edit_pop_message('确定', is_default=True)
    msg = base.tip_message()
    print(f'获取提示信息为{msg}')
    assert '提交成功' == msg
    # page.switch_to_drag_iframe()
    base.switch_to_edit_iframe()
    submit_state = edit_page.get_only_read_text('计划状态')
    print(f'提交后计划状态为：{submit_state["计划状态"]}')
    assert '待发布' == submit_state["计划状态"]


@pytest.mark.parametrize('expected_results', [
    {'使用分公司': '沧州分公司', '所属分公司': '沧州分公司', '规格型号': 'ZX7-500S', '占现市场价比例': '40'}])
def test_year_plan_edit_sublist_submit2(login_driver_new, expected_results):
    """
    功能：测试年计划提交功能
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('00101', '装备公司设备工程部', '陈钊')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='待发布', 计划类型='小修', 编制人='白应德', 需求数=1)
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    # page.switch_to_drag_iframe()
    base.switch_to_edit_iframe()
    edit_page = EditPage(login_driver_new, json_path)
    submit_state = edit_page.get_only_read_text('计划状态')
    print(f'提交前计划状态为：{submit_state["计划状态"]}')
    base.iframe.edit_button("发布")
    edit_page.edit_pop_message('确定', is_default=True)
    msg = base.tip_message()
    print(f'获取提示信息为{msg}')
    assert '发布成功' == msg
    # page.switch_to_drag_iframe()
    base.switch_to_edit_iframe()
    submit_state = edit_page.get_only_read_text('计划状态')
    print(f'提交后计划状态为：{submit_state["计划状态"]}')
    assert '执行中' == submit_state["计划状态"]


@pytest.mark.parametrize('expected_results', [
    {'使用分公司': '沧州分公司', '所属分公司': '沧州分公司', '规格型号': 'ZX7-500S', '占现市场价比例': '40'}])
def test_year_plan_edit_sublist_submit3(login_driver_new, expected_results):
    """
    功能：子表没有维护完整 无法提交
    """
    # find = Find(login_driver_new)
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='草稿', 计划类型='小修', 编制人='白应德',
                          计划名称='测试数据-next', 需求数='=11')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')

    base.switch_to_edit_iframe()
    edit_page = EditPage(login_driver_new, json_path)
    submit_state = edit_page.get_only_read_text('计划状态')
    print(f'提交前计划状态为：{submit_state["计划状态"]}')
    base.iframe.edit_button('审核完成')
    msg = base.tip_message()
    print(f'获取提示信息为{msg}')
    assert '请先检查明细列表的内容是否填写完整！' == msg
    # page.switch_to_drag_iframe()
    base.switch_to_edit_iframe()
    submit_state = edit_page.get_only_read_text('计划状态')
    print(f'提交后计划状态为：{submit_state["计划状态"]}')
    assert '草稿' == submit_state["计划状态"]


@pytest.mark.parametrize('case,expected_results',
                         [(
                                 {'设备编号': {'设备编号': '361990006CZ'}, '维修原因': '周期到期', '预算': '200',
                                  '计划实施时间': '1月,2月'},
                                 ['设备编号: 不能为空', '维修原因: 不能为空', '预算: 不能为空',
                                  '计划实施时间: 不能为空']
                         )])
def test_year_plan_edit_sublist_add_required(login_driver_new, case, expected_results):
    """
        功能：年计划子表必填校验
        """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='草稿', 计划类型='小修', 编制人='白应德',
                          计划名称='测试数据-自动化流程数据')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    base.switch_to_edit_iframe()
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    base.list_form.list_button('新增')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\明细\年计划明细.json'
    edit_page = EditPage(login_driver_new, json_path)
    actual_results = edit_page.edit_process(**case)
    print(f'实际结果为：{actual_results}')
    for expected_result, actual_result in zip(expected_results, actual_results):
        # print(f'预期结果：{expected_result}')
        # print(f'实际结果：{actual_result}')
        assert expected_result == actual_result


@pytest.mark.parametrize('case,expected_results',
                         [(
                                 {'设备编号': {'设备编号': '361990006CZ'}, '维修原因': '周期到期', '预算': '200',
                                  '计划实施时间': '1月,2月'},
                                 ['设备编号: 不能为空', '维修原因: 不能为空', '预算: 不能为空',
                                  '计划实施时间: 不能为空']
                         )])
def test_year_plan_edit_sublist_import(login_driver_new, case, expected_results):
    """
    测试年计划编辑子列表导入功能。
    #改用例因为已经执行过  可能导致失败（数据无法重复导入）
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='草稿', 计划类型='小修', 编制人='白应德', 需求数='is null')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    base.switch_to_edit_iframe()
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    base.list_form.upload_files(
        r"D:\pycharm\MYFtestframework\assertion_sql\年计划\小修设备导入测试用例.xlsx")
    # 如果需要，可以点击上传按钮
    base.list_form.list_button('设备导入')
    time.sleep(2)
    actual_result = base.tip_message()
    print(f'预期结果：{actual_result}')
    assert '导入成功7条' == actual_result


@pytest.mark.parametrize("case,expected_results",
                         load_json(
                             r"D:\pycharm\MYFtestframework\JSON\JSON_case\年计划\年计划小修异常文件导入提示用例.json")
                         )
def test_year_plan_edit_sublist_import2(login_driver_new, case, expected_results):
    """
    功能：年计划子表导入错误数据
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='草稿', 计划类型='小修', 编制人='白应德')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    base.switch_to_edit_iframe()
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()

    base.list_form.upload_files(case)
    # 如果需要，可以点击上传按钮
    base.list_form.list_button('设备导入')
    time.sleep(2)
    base.switch_to_list_iframe()
    actual_result = base.drag_message(is_default=True)
    print(f'case：{case}')
    print(f'实际结果：{actual_result}')
    print(f'预期结果：{expected_results}')
    assert expected_results == actual_result


def test_year_plan_edit_sublist_batch_add(login_driver_new):
    """
    年计划子表批量新增功能用例。
    """
    login = LoginPageNew(login_driver_new)
    login.json_login('060S', '分公司设备管理员', '白应德')
    time.sleep(1)
    base = BasePageOperation(login_driver_new)
    base.switch_to_module_iframe('项目管理,年计划提报')
    time.sleep(0.5)
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    query_page = QueryPage(login_driver_new, json_path)
    query_page.list_input(['list'], 年度=2025, 计划状态='草稿', 计划类型='小修', 编制人='白应德', 需求数='>1')
    base.list_form.list_button('查询')
    base.list_form.list_button('查看')
    base.switch_to_edit_iframe()
    json_path = r'D:\pycharm\MYFtestframework\JSON\JSON_page\年计划\年计划.json'
    edit_page = EditPage(login_driver_new, json_path)
    first_eq20 = edit_page.get_only_read_text('需求数')
    print(f'需求数为：{first_eq20["需求数"]}')
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    count = base.list_form.data_count()
    print(f'新增前需求数为：{count}')
    base.list_form.list_button("批量添加设备")
    base.switch_to_drag_iframe()
    # 批量添加设备
    json_path2 = r"D:\pycharm\MYFtestframework\JSON\JSON_page2\设备基础管理\生产设备总账.json"
    query_page2 = QueryPage(login_driver_new, json_path2)
    query_page2.drag_input(['list', 'edit'], 设备编号="361990006CZ")
    last_eq20 = edit_page.get_only_read_text('需求数')
    print(f'新增后需求数为：{last_eq20["需求数"]}')
    base.foot_tabs.click_tabs('明细')
    base.switch_to_foot_tabs_iframe()
    time.sleep(0.5)
    count_new = base.list_form.data_count()
    print(f'保存后的数据总数：{count_new}')
    assert int(last_eq20["需求数"]) - int(first_eq20["需求数"]) == 1
    assert int(count_new) - int(count) == 1
