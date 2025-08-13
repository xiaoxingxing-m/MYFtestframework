import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from POM2.Base.Base_page_operation import BasePageOperationNew
from POM2.Base.edit_page_operation import EditPage
from POM2.Base.list_page_operation import QueryPage
from POM2.Miracle_Page.log import LoginPageNew


def driver1():
    driver = webdriver.Chrome()
    driver.get("http://172.16.20.190:9099/oaquery/main.do")
    driver.maximize_window()
    return driver


driver = driver1()
base = BasePageOperationNew(driver)
a = LoginPageNew(driver)
a.login2('mayaof', 'Yufeng0916!@##')
# base.main_fit.menu_p('考勤系统')
base.switch_to_module_iframe('考勤系统,工作日志,工作日志')

#获取所有字段属性
# base.list_form.list_button_class('新增')
# base.switch_to_edit_iframe()
# tabs_edit = base.tabs_edit_form('编辑')
# print(tabs_edit.all_input_box_properties())

'''
列表页操作-查询操作
***************************************************************
'''
# 获取所有的按钮权限
print('列表页所有的按钮为：',base.list_form.list_button_text())
JSON_page2 = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\工作日志.json'
query_page = QueryPage(driver,JSON_page2)

query_page.list_text('recordTime','2023-02')
base.list_form.list_button_class('查询')
print(base.list_form.get_list_data())
base.list_form.reset_query() #重置条件
#
query_page.list_combobox('createUserId','孙金付')
base.list_form.list_button_class('查询')
base.list_form.reset_query() #重置条件  teamId

query_page.list_combobox('teamId', 'VIP,安琪拉')
base.list_form.list_button_class('查询')
base.list_form.reset_query()  # 重置条件  teamId


#组合查询
query_page.list_input(['list'], 项目经理={'用户名':'林艳', '部门': {'部门名称':'=软件技术部'}},工作分类='其他',
                      技术经理={'用户名':'林艳'})  # 重置条件  teamId
base.list_form.list_button_class('查询')
time.sleep(2)








'''
编辑页操作

base.list_form.list_button_class('新增')
base.switch_to_edit_iframe()
tabs_edit = base.tabs_edit_form('编辑')

#获取所有按钮权限，以及所有的字段
print('编辑页所有的按钮：',base.iframe.edit_button_text())
print('编辑页所有的字段：',tabs_edit.edit_fields())

# 获取只读字段的值
print('填写人字段的值为:',tabs_edit.get_input_text('createUserId'))
print('部门的值为：',tabs_edit.get_input_text('deptId'))

# 编辑内容输入
JSON_page2 = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\工作日志.json'
edit_page = EditPage(driver, JSON_page2,'编辑')

# edit_page.edit_drag_combobox('projectId', 'Miracle产品-OA')
# edit_page.edit_textarea('workContent', '测试数据')
# edit_page.edit_text('workAddress', '测试数据')
# time.sleep(0.3)
# edit_page.edit_combobox('eq2', '综合群')

# 流程输入
edit_page.edit_input_class(项目 = 'Miracle产品-OA',工作内容= '测试数据',工作地点= '测试地点',列支群='综合群')
base.iframe.edit_button_class('保存')
#获取提示信息
print('保存后提示信息为',base.tip_message())
time.sleep(5)
'''



'''
右侧子表
***************************
'''
base.list_form.list_button_class('查看')
base.switch_to_edit_iframe()
base.edit_tabs.click_tabs('本人相关')
tabs_edit = base.tabs_edit_form('本人相关')
base.switch_to_main_tabs_iframe()

print('【本人相关】子表按钮权限为：',base.list_form.list_button_text())

JSON_page2 = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\工作日志.json'
q2 = QueryPage(driver, JSON_page2)
q2.list_text('workContent','测试数据')
#移动到输入框的位置
base.query_box_table.move_to_element('xitong')
time.sleep(0.5)
q2.list_combobox('xitong','手动填写')


base.query_box_table.move_to_element('createDate')
time.sleep(0.5)
q2.list_text('createDate','2023-02-01')

base.query_box_table.move_to_element('recordTime')
time.sleep(0.5)
q2.list_text('recordTime','2023-02-01')
time.sleep(2)
