import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


# from selenium.webdriver.chrome.options import Options
# options = Options()
# options.add_argument("--headless")  # 无头模式
# driver = webdriver.Chrome(options=options)


def driver1():
    driver = webdriver.Chrome()
    # driver.get("http://172.16.80.101:8090/ptai/login.do")
    driver.get("http://172.16.81.24:7001/kmisb/main.do")
    driver.maximize_window()
    return driver

driver = driver1()
driver.find_element(By.ID, 'username')
# base = BasePageOperationNew(driver)
# log = LoginPageNew(driver)
# log.login('shenyx','Kmis@123')
'''
列表页
#

base.switch_to_module_iframe('配属管理,客车新造,配属申请')
print(base.list_form.list_button_text())
print(base.list_form.data_count())
# json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\工作日志.json'
# query_page = QueryPage(driver,json_path)
# query_page.list_text('jxId','JX00554B0250600055')
# base.list_form.list_button_class('查询')

#获取页面数据
# print(base.list_form.get_list_data())
# base.list_form.reset_query() #重置条件
#
# time.sleep(0.2)
# query_page.list_combobox('tTypeId','18A')
# time.sleep(0.2)
# query_page.list_combobox('tKindId','YZ')
# time.sleep(0.2)
# query_page.list_combotree('xc','A1')
# query_page.list_text('stationIdGive','齐齐哈尔北车辆段')
# # time.sleep(2)
'''

'''
编辑页操作
'''
#
# base.switch_to_module_iframe('运用管理,调度综合管理,扣修管理,车统-23')
# base.list_form.list_button_class('新增')
# base.switch_to_edit_iframe()
# #获取编辑页的按钮
# print('编辑页按钮为：',base.iframe.edit_button_text())
# #获取编辑页的字段
# print(base.edit_form.edit_fields())
# json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\工作日志.json'
# edit_page = EditPage(driver, json_path)
#
# #输入数据，并获取提示框信息
# edit_page.edit_text('tId','01234')
# base.iframe.edit_button_class('保存')
#
# #获取提示框信息，点击提示框按钮
# print('提示框信息为：',edit_page.edit_pop_message())
# edit_page.edit_pop_message('确定')
# # time.sleep(2)
#
# base.switch_to_edit_iframe()
# #下拉框输入
# edit_page.edit_combotree('xc','临修,换轮临修')
#
# #下拉弹出框输入
# edit_page.edit_combobox('stationIdRepair','上海客车技术整备所')
# #获取弹出框信息
# print('弹出框信息：',edit_page.edit_pop_message(is_default=False))
#
# #点击弹出框按钮
# edit_page.edit_pop_message('确定',is_default=False)
# time.sleep(2)


'''
列表下拉框多选
*****************************************************

base.switch_to_module_iframe('配属管理,客车新造,临时卡片')

print(base.list_form.list_button_text())
json_path = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\考勤\工作日志.json'
query_page = QueryPage(driver,json_path)
query_page.list_combobox('tKindId','CA,GW')
time.sleep(1)
base.list_form.list_button_class('查询')
time.sleep(3)
'''


'''
底部子表功能，获取底部提示信息
*****************************************************

base.switch_to_module_iframe('配属管理,客车封存,封存车管理')
# base.list_table.choose_row01()
time.sleep(3)
base.list_table.choose_row01_new()
#获取提示信息
base.list_form.list_button_class('上报')
print('点击上报后的提示信息为：'base.tip_message())


base.switch_to_list_iframe()
base.list_form.list_button_class('查看')

base.switch_to_edit_iframe()
#获取编辑页的按钮和字段
print('编辑页按钮权限为：',base.iframe.edit_button_text())
print('编辑页字段为：',base.edit_form.edit_fields())

#点击底部标签，并切换到iframe
base.foot_tabs.click_tabs('封存车明细')
base.switch_to_foot_tabs_iframe()
print('封存车明细数据为：',base.list_form.get_list_data())
'''


'''
列表页的  按钮弹出框
*****************************************************

base.switch_to_module_iframe('配属管理,客车新造,新配属交付')
base.list_table.choose_row01()
base.list_form.list_button_class('上报')
print('弹出框提示信息为：',base.drag_message(is_default=False))
base.drag_message(button_name='取消',is_default=False)
time.sleep(2)
'''

'''
切换nav标签(列表页中的列表页)
*****************************************************

base.switch_to_module_iframe('配属管理,客车新造,配属申请')
base.nav_tabs.nav_tab_button('无效配属')
time.sleep(1)
base.switch_to_nav_iframe()
time.sleep(1)
print('列表页按钮权限为：',base.list_form.list_button_text())
print('列表页按数据总数为：',base.list_form.data_count())

base.list_form.list_button_class('查看')
print('不选择数据，点击查看的提示信息为',base.drag_message(is_default=False))
time.sleep(2)
#返回首页，演示switch_target_iframe功能
driver.switch_to.default_content()
base.switch_target_iframe(['list','nav'])
print('已经切换到列表页，获取数据总数',base.list_form.data_count())
'''

'''
切换nav标签，然后切换到底部的明细页
*****************************************************

base.switch_to_module_iframe('运用管理,调度综合管理,运行管理,车次维护')
base.nav_tabs.nav_tab_button('历史车次信息')
base.switch_to_nav_iframe()
print('列表页按钮权限为：',base.list_form.list_button_text())
print('列表页按数据总数为：',base.list_form.data_count())

list_form= base.iframe.list_form()
element = base.list_table.row01_element()
actions = ActionChains(driver)
actions.click( element).perform()
actions.double_click(element).perform()

la = LayoutBorder(driver,list_form)
tabs = la.bottom_tabs()
tabs_table = TabsTableNew(driver,tabs)
time.sleep(1)
tabs_table.click_tabs('停靠站维护')
tabs_table.click_tabs('车次走行公里')
iframe = tabs_table.tab_iframe()
driver.switch_to.frame(iframe)
print('获取页面数据，证明已经切换回来',base.list_form.get_list_data())

time.sleep(2)
'''



'''
LayoutBorder
*****************************************************************

base.switch_to_module_iframe('运用管理,借用管理,借用情况查询,成组借用查询')
base.list_form.list_button_class('查询')
time.sleep(1)
list_form= base.iframe.list_form()
element = base.list_table.row01_element()
element.click()
actions = ActionChains(driver)
ActionChains(driver).move_to_element(element).click().perform()
# driver.execute_script("arguments[0].click();", element)
time.sleep(1)

la = LayoutBorder(driver,list_form)
tabs = la.bottom_tabs()
tabs_table = TabsTableNew(driver,tabs)
time.sleep(1)
tabs_table.click_tabs('成组借用明细')
tabs_table.click_tabs('车次走行公里')
iframe = tabs_table.tab_iframe()
driver.switch_to.frame(iframe)
print('获取页面数据，证明已经切换回来',base.list_form.get_list_data())
'''