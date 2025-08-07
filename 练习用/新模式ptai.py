import time

from selenium import webdriver

from POM2.Base.Base_field_attribute import FieldAttribute
from POM2.Base.Base_page_operation import BasePageOperationNew
from POM2.Base.edit_page_operation import EditPage
from POM2.Base.list_page_operation import QueryPage
from POM2.Miracle_Page.log import LoginPageNew


def driver1():
    driver = webdriver.Chrome()

    driver.get("http://172.16.80.101:8090/ptai/main.do")
    driver.maximize_window()
    return driver


driver = driver1()
base = BasePageOperationNew(driver)
a = LoginPageNew(driver)
a.login('梁建桐','Sbgl.2023')


'''
列表页操作
*********************************************************************

base.switch_to_module_iframe('设备基础管理,设备台账,货车检修设备台账')
#输出列表页按钮
print(base.list_form.list_button_text())
#移动到元素
base.query_box_table.move_to_element('memo')
q_p = QueryPage(driver)
q_p.list_text('memo','铁总要求')

base.query_box_table.move_to_element('status')
q_p.list_combobox('status','在用')
base.list_form.list_button('查询')
#加载数据，并获取
base.list_form.load_data()
print(base.list_form.get_list_data())
time.sleep(2)

#弹出框选择数据
base.query_box_table.move_to_element('moveUserId')
aaa = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\基础弹框字典\人员弹出框.json'
fi = FieldAttribute(aaa)
t=fi.data
print( t)
q_p.list_pop(['list'], t,'moveUserId',t,登录名='王玉全',单位='陕西分公司',部门={'单位名称':'闸瓦组'})
'''

'''
编辑页操作
*********************************************************************

base.switch_to_module_iframe('设备基础管理,设备台账,货车检修设备台账')
base.list_table.choose_row01()
base.list_form.list_button('查看')
#跳转到编辑页
base.switch_to_edit_iframe()

#输出编辑页所有的功能按钮
print(base.iframe.edit_button_text())



edit = EditPage(driver,'编辑')
#输出编辑页所有的字段
print(edit.edit_page.edit_fields())
#输出编辑页只读框的值
print(edit.edit_page.get_input_text('statusDate'))
print(edit.edit_page.get_input_text('usageStatus'))

#点击右侧的作业记录模块，并跳转到页面
base.edit_tabs.click_tabs('作业记录')
base.switch_to_main_tabs_iframe()


#作业记录的编辑页
edit3 = EditPage(driver)
print(edit3.edit_page.get_input_text('assetId'))
print(edit3.edit_page.get_input_text('description'))
print(edit3.edit_page.get_input_text('eq1'))


#点击底部标签并跳转到到页面
base.foot_tabs.click_tabs('润滑保养记录')
base.switch_to_foot_tabs_iframe()
#输出所有的列表页按钮，证明跳转成功
print(base.list_form.list_button_text())
#查询框输入
q3 = QueryPage(driver)
q3.list_text('dormerNum','RH2024110121137113')


#返回编辑页
base.switch_to_edit_iframe()

#点击编辑页按钮，获取提示信息
base.iframe.edit_button('状态变更')
print(base.tip_message())

base.switch_to_edit_iframe()
base.iframe.edit_button('启封')
print(base.tip_message())


base.switch_to_edit_iframe()
base.iframe.edit_button('状态变更历史')
base.switch_to_drag_iframe()
print(base.list_form.list_button_text())
print(base.list_form.get_list_data())
'''


'''
***********************************************************************************
'''
#下面有子表的
#提交工作流

base.switch_to_module_iframe('设备基础管理,封存设备报废')
q_p = QueryPage(driver)
aaa = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\封存设备报废\主表.json'
fi = FieldAttribute(aaa)
t=fi.data


#列表页输入数据
q_p.list_input(['list'],t,报废类型='正常报废设备',报废日期= '2025-06-13 14:18',申请人={'登录名':'liujinxiu','单位':'包头分公司','部门': {'单位ID':'040S'}})
base.list_form.list_button('查询')
time.sleep(2)

base.list_form.list_button('新增')
base.switch_to_edit_iframe()
edit = EditPage(driver)
# print(edit.edit_page.edit_fields())
# edit.edit_combobox('eq02','正常报废设备')
# edit.edit_combobox('eq01','设备折旧完毕')

edit.edit_input(t,报废类型='正常报废设备',报废原因='设备折旧完毕')

base.iframe.edit_button('保存')


base.foot_tabs.click_tabs('设备列表')
#切换到底部的iframe
base.switch_to_foot_tabs_iframe()

#会输出文字类型的按钮名称
print(base.list_form.list_button_text())

#图片类型的按钮
base.list_form.list_button_new('新增',pic=True)

#切换到新增页面
base.switch_to_edit_iframe()
edit2 = EditPage(driver)
aaa2 = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\封存设备报废\子表\设备列表.json'
fi = FieldAttribute(aaa2)
t2=fi.data
edit2.edit_input(t2,设备编号={'设备编号': '469990078CZ', '操作工':{'用户名': '张振山'}})
base.iframe.edit_button('保存')
base.iframe.edit_button('关闭')

#返回到主表，提交工作流
base.switch_to_edit_iframe()

#提交工作流操作
base.edit_form.submit_workflow('提交')
#先返回主页面
driver.switch_to.default_content()
base.button_dragwindow.workflow_input('同意提交')
base.button_dragwindow.workflow_button('提交')
time.sleep(2)

#获取提示信息
print(base.tip_message())



























