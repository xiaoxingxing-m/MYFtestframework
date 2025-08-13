import time
from selenium import webdriver
from POM2.Base.Base_page_operation import BasePageOperationNew
from POM2.Base.edit_page_operation import EditPage
from POM2.Base.list_page_operation import QueryPage
from POM2.Miracle_Page.log import LoginPageNew


def driver1():
    driver = webdriver.Chrome()
    driver.get("http://172.16.20.253:6080/szfd_zz/login.do")
    driver.maximize_window()
    return driver


driver = driver1()
base = BasePageOperationNew(driver)
log = LoginPageNew(driver)
log.login('songjw', 'Aa.123qwe')

'''
新增，提交工作流操作
******************************************************************

base.switch_to_module_iframe('天窗管理,次日作业计划')

base.list_form.list_button_class('新增')

base.switch_to_edit_iframe()
json_path2 = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\次日作业计划.json'
edit = EditPage(driver, json_path2, '编辑')
print(edit.edit_page.all_input_box_properties())

edit.edit_input_class(作业日期='2025-07-01', 编制单位='郑州房建公寓段', 编制车间='安阳维修车间',
                编制人={'用户名': '测试主管业务'},
                编制日期='2025-07-02')
time.sleep(1)
# 展开/关闭总段页
edit.edit_page.legend_label_button('车间审核')
time.sleep(1)
base.iframe.edit_button_class('保存')
# edit.edit_page.submit_workflow('提交')

# driver.switch_to.default_content()
# base.button_dragwindow.workflow_button('提交')
# time.sleep(2)
# #提交工作流
base.workflow_submit('提交')
base.workflow_input('提交')
'''


'''
字段类型的列表页
******************************************************************

base.switch_to_module_iframe('天窗管理,天窗点外周计划作业表')
base.list_table.choose_row01_new()
base.list_form.list_button_class('查看')

base.switch_to_edit_iframe()

#切换到周计划明细的iframe
base.switch_to_wrapper_iframe('周计划明细')
#输出按钮名称，证明切换成功
print(base.list_form.list_button_text())
json_path2 = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\次日作业计划.json'
#各种类型的输入
qur_page = QueryPage(driver,json_path2)
qur_page.list_text('jobDate', '2025-07-01')
qur_page.list_combobox('workGroup', '洛阳检修班')
qur_page.list_combobox('gtpt', '普铁')
tt={'线名':{'ID':'lineName'},'行别':{'ID':'lineType'},'高铁普铁':{'ID':'gtpt'}}
qur_page.list_pop(['edit', 'wrapper'], tt,label_name='周计划明细',pop_name='railLine',线名='朱李线')
print(base.list_form.list_button_text())
time.sleep(2)
'''
