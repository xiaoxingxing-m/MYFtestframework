import time

import pytest

from POM.Base.Base_page_operation import BasePageOperation
from POM.Base.edit_page_operation import EditPage
from POM.Miracle_Page.log import LoginPageNew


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
    page.list_form.list_button_class('新增')
    page.switch_to_edit_iframe()
    json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page\封存设备报废\主表.json'
    edit = EditPage(login_driver_new, json_path)
    actual_results = edit.edit_process(**case)
    for expected_result, actual_result in zip(expected_results, actual_results):
        print(f'预期结果：{expected_result}')
        print(f'实际结果：{actual_result}')
        assert expected_result == actual_result