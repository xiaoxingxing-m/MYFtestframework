import base64
import json
from contextlib import contextmanager
import os
import glob
import cx_Oracle
import openpyxl
import requests
from selenium import webdriver
from selenium.webdriver import Chrome, Firefox, Ie, Edge, Safari, ActionChains
from commons.decorator import time_decorator

with open('config.json') as f:
    config = json.load(f)


# 获取对应的浏览器驱动
def get_webdriver(name: str = "Chrome"):
    # 根据调用获取浏览器的实参来返回对应的驱动
    # 将具体浏览器实参名字进行整理，将所有浏览器的名字转化为小写，在返回对应的驱动
    name = name.lower()
    name = name.replace(" ", "")
    # print(name)
    # if name == "chrome":
    #     return Chrome()
    # elif name == "firefox":
    #     return Firefox()
    match name:
        case "chrome":
            return Chrome()
        case "chrome":
            return Firefox()
        case "ie":
            return Ie()


def save_cookies(driver):
    cookies = driver.get_cookies()
    cookies = {cookie['name']: cookie['value'] for cookie in cookies}
    return cookies


def load_cookies(driver):
    # 放页面没有cookie信息时候，需要先正常登录保存cookie
    try:
        with open("cookie.json") as f:
            cookies = json.loads(f.read())
        for cookie in cookies:
            # 读取json文件里面所有cookie信息
            driver.add_cookie(cookie)
        else:
            driver.refresh()
    except:
        print("目前页面没有可以使用的cookie信息，需要正常登录获取cookie保持在使用")


# 用例执行之后删除生成的没用文件
def del_useless_files():
    # 指定目录
    directory = r'D:\pycharm\PythonProjectptai\report'
    # 定义要删除的文件后缀名列表
    file_extensions = ['*container.json', '*attachment.txt', '*result.json']
    # 初始化一个空列表来存储要删除的文件路径
    files_to_delete = []
    # 遍历文件后缀名列表，并找到匹配的文件
    for extension in file_extensions:
        files_to_delete.extend(glob.glob(os.path.join(directory, extension)))
    # 打印找到的文件列表（可选）
    # print("Files to delete:", files_to_delete)
    # 遍历并删除这些文件
    for file_path in files_to_delete:
        try:
            os.remove(file_path)
            # print(f'Deleted file: {file_path}')
        except OSError as e:
            print(f'Error deleting file {file_path}: {e}')


@contextmanager
def connect_oracle(sql):
    # 确保finally中正常管理，如果 cursor 或 connection 的初始化失败（例如，连接数据库时抛出异常），
    # 调用 close() 会导致新的异常。
    connection = None
    cursor = None
    oracle_connect = config["oracle_connect"]
    try:
        # connection = cx_Oracle.connect("ptai/Aa#123456@172.16.80.101:1521/ptai")
        connection = cx_Oracle.connect(oracle_connect)
        # 创建游标对象
        cursor = connection.cursor()
        # 执行查询
        cursor.execute(sql)
        # 返回查询结果
        yield cursor.fetchall()
    except Exception as e:
        print(f"Error: {e}")
        # 根据需求，可以选择重新抛出异常，而不是返回 None
        # raise
        yield []
    finally:
        if cursor is not None:
            cursor.close()  # 确保游标关闭
        if connection is not None:
            connection.close()  # 确保连接关闭


@contextmanager
def connect_oracle_new(sql_statement, parameterization=None):
    connection = None
    cursor = None
    oracle_connect = config["oracle_connect"]
    try:
        # connection = cx_Oracle.connect("ptai/Aa#123456@172.16.80.101:1521/ptai")
        connection = cx_Oracle.connect(oracle_connect)
        # 创建游标对象
        cursor = connection.cursor()
        # 执行查询
        if parameterization is None:
            cursor.execute(sql_statement)
        else:
            cursor.execute(sql_statement, parameterization)
        # 返回查询结果
        yield cursor.fetchall()
    except Exception as e:
        print(f"Error: {e}")
        # 根据需求，可以选择重新抛出异常，而不是返回 None
        yield []
    finally:
        if cursor is not None:
            cursor.close()  # 确保游标关闭
        if connection is not None:
            connection.close()  # 确保连接关闭


# sql_query = "SELECT * FROM your_table"
# 当使用 with 语句时，Python会自动调用生成器的 __next__() 方法（即执行到 yield 之前）
# with connect_oracle_new(sql_query) as result:
#     if result is not None:
#         for row in result:
#             print(row)
#     else:
#         print("Query failed or returned no results.")


def format_output(s):
    if isinstance(s, str):
        try:
            return int(s)
        except ValueError:
            try:
                return float(s)
            except ValueError:
                return s
    elif s is None:
        return ''
    else:
        return s


def load_json(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        raise "错误：用户数据文件未找到"
        # return None
    except json.JSONDecodeError:
        raise "错误：用户数据文件格式不正确"
        # return None


@time_decorator
# 获取用户ID{"umkq4SVHCiAI3X1I": {"用户名": "刘宏","登录名": "刘宏"}}
# 适用于人员有多角色
def get_user_id():
    sql2 = 'select m.user_id,m.user_name,m.login_name from mf_user m'
    with connect_oracle(sql2) as results:
        result = {
            item[0]: {
                '用户名': item[1],
                '登录名': item[2]
            }
            for item in results
        }
        # 写入 JSON 文件（注意路径处理）
        file_path = r'D:\pycharm\MYFtestframework\JSON\USER_JSON\user_id1.json'  # 使用原始字符串
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(json.dumps(result, ensure_ascii=False, indent=4))  # ensure_ascii=False 支持中文


# 获取元素的所有属性
def all_attributes(element):
    """使用JavaScript获取所有属性"""
    return element.parent.execute_script(
        "const attr = {};"
        "for (let i = 0; i < arguments[0].attributes.length; i++) {"
        "  const {name, value} = arguments[0].attributes[i];"
        "  attr[name] = value;"
        "}"
        "return attr;",
        element
    )


# 模拟鼠标双击
def dispatchEvent(login_driver_new, element):
    login_driver_new.execute_script("""
            var element = arguments[0];
            var event = new MouseEvent('dblclick', {
                bubbles: true,
                cancelable: true,
                view: window
            });
            element.dispatchEvent(event);
        """, element)


def base64_api():
    with open('验证码.png', 'rb') as f:
        base64_data = base64.b64encode(f.read())
        b64 = base64_data.decode()
    data = {"username": 'ma102062742', "password": 'Aa123456', "typeid": 1003, "image": b64}
    result = json.loads(requests.post("http://api.ttshitu.com/predict", json=data).text)
    if result['success']:
        return result["data"]["result"]
    else:
        # ！！！！！！！注意：返回 人工不足等 错误情况 请加逻辑处理防止脚本卡死 继续重新 识别
        return result["message"]


# # 获取需求内容   将需求文档写在excel中，第一列为角色名，第二列为模块名
# def requirement_document_excel(excel_catalogue):
#     data_dict = {}
#     workbook = openpyxl.load_workbook(excel_catalogue)
#     sheet = workbook.active
#     # 遍历工作表中的行（从第一行开始，因为第一行通常是标题行）
#     # values_only=True：当设置为True时，迭代返回的将不再是单元格对象，而是单元格中的值。
#     # 这意味着每一行将是一个包含单元格值的元组（tuple），而不是包含单元格对象的元组。
#     # 这对于只需要数据而不关心单元格格式或类型的情况非常有用。
#     for row in sheet.iter_rows(min_row=1, values_only=True):
#         # row[0] 是第一列的值，作为字典的键
#         # row[1] 是第二列的值，作为字典的值
#         key = row[0]
#         value = row[1]
#         # 将键值对添加到字典中
#         data_dict[key] = value
#     # 打印字典以验证结果
#     return data_dict


# 获取用例[(),(),()],针对*args用法
# 元组里面的每一个元素也都是元组
# def excel_case(excel_path, num=None):
#     workbook = openpyxl.load_workbook(excel_path)
#     sheet = workbook.active
#     # 遍历工作表中的行（从第一行开始，如果第一行不是标题行）
#     # values_only=True：当设置为True时，迭代返回的将不再是单元格对象，而是单元格中的值。
#     # 这意味着每一行将是一个包含单元格值的元组（tuple），而不是包含单元格对象的元组。
#     excel_data = []
#     for row in sheet.iter_rows(min_row=1, values_only=True):
#         # 判断你有没有输入参数
#         if num:
#             row_list = list(row)
#             element = row_list[num - 1]
#             # 判断你选择的这个元素是不是需要解包*args
#             if isinstance(element, str) and ',' in element:
#                 row_list[num - 1] = tuple(element.split(','))
#             else:
#                 row_list[num - 1] = (element,)
#             excel_data.append(tuple(row_list))
#         else:
#             excel_data.append(row)
#     return excel_data


# def query_case(excel_path) -> list[list]:
#     """
#     功能:专门用于查询条件case
#     :param excel_path: 文件地址
#     :return: 一条测试用例[['字段名','查询内容','Sql语句'],['字段名','查询内容','Sql语句']]
#     """
#     workbook = openpyxl.load_workbook(excel_path)
#     sheet = workbook.active
#     row = [list(row) for row in sheet.iter_rows(min_row=1, values_only=True)]
#     return row

# def format_datatime(date_format):
#     # 将json中的时间格式转换为strftime函数支持的常见格式
#     if date_format == 'yyyy-MM-dd HH:mm':
#         return "%Y-%m-%d %H:%M"
#     elif date_format == 'yyyy-MM-dd HH:mm:ss':
#         return '%Y-%m-%d %H:%M:%S'
#     elif date_format == 'yyyy-MM-dd':
#         return '%Y-%m-%d'
#     elif date_format == 'yyyy':
#         return '%Y'
#     elif date_format == 'yyyy-MM':
#         return '%Y-%m'


# # 格式化数据库查询出来的日期格式
# def query_assertion(sql, time_format=None):
#     with connect_oracle(sql) as results:
#         expected_result = []
#         for row in results:
#             if isinstance(row[0], datetime):
#                 row_new = row[0].strftime(time_format)
#                 expected_result.append(row_new)
#             else:
#                 expected_result.append(row[0])
#         return expected_result


# @time_decorator
# # 在用户json文件中根据部门ID和角色，查找用户
# def find_user(dept_id, role, log_name=None):
#     data = load_json(r'D:\pycharm\MYFtestframework\JSON\USER_JSON\user_json.json')
#     matching_users = []
#     for user in data:
#         if log_name:
#             if user['单位ID'] == dept_id and user['角色'] == role and user['登录名'] == log_name:
#                 return user['登录名']
#         else:
#             if user['单位ID'] == dept_id and user['角色'] == role:
#                 matching_users.append(user['登录名'])
#     return matching_users[0] if matching_users else print("未找到匹配的用户")

# @time_decorator
# 将数据库查询出来的人员，创建为用户json文件
# def create_user_json():
#     from POM.project.BaseUser import User
#     c = (User.all_role_user())
#     users_list = []
#     for i in c:
#         # 创建一个新的字典
#         user_dict = {'单位ID': i[0], '角色': i[1], '登录名': i[2]}
#         users_list.append(user_dict)
#     # 将整个列表写入 JSON 文件
#     file_path = r'D:\pycharm\MYFtestframework\JSON\USER_JSON\user_json.json'
#     with open(file_path, 'w', encoding='utf-8') as file:
#         json.dump(users_list, file, ensure_ascii=False, indent=4)
#         print(r"人员初始化完毕，用户数据已保存为 JSON 文件：{file_path}")


# # 参数化连接数据库，参数sql_statement为sql语句，返回值cursor.fetchall()
# @contextmanager
# def connect_oracle_parameterization(sql_statement, parameterization):
#     connection = None
#     cursor = None
#     try:
#         connection = cx_Oracle.connect("ptai/Aa#123456@172.16.80.101:1521/ptai")
#         # 创建游标对象
#         cursor = connection.cursor()
#         # 执行查询
#         cursor.execute(sql_statement, **parameterization)
#         # 返回查询结果
#         yield cursor.fetchall()
#     except Exception as e:
#         print(f"Error: {e}")
#         # 根据需求，可以选择重新抛出异常，而不是返回 None
#         yield []
#     finally:
#         if cursor is not None:
#             cursor.close()  # 确保游标关闭
#         if connection is not None:
#             connection.close()  # 确保连接关闭
'''
def import_file(self, loc: str, folder, file):
    e1 = self.find_e(By.XPATH, loc)
    ActionChains(self.new_driver).click(e1).perform()
    folder = folder  # 文件夹地址
    file1 = file  # 文件名
    win1 = pywinauto.Desktop()
    # 选择文件上传的窗口 窗口句柄默认为‘打开’
    bow1 = win1['打开']
    # 选择文件地址输入框，点击激活
    bow1["Toolbar3"].click()
    # 键盘输入上传文件的路径
    send_keys(folder)
    # 键盘输入回车，打开该路径
    send_keys("{VK_RETURN}")
    # 选中文件名输入框，输入文件名
    bow1["文件名(&N):Edit"].type_keys(file)
    # 点击打开
    bow1["打开(&O)"].click()
    # time.sleep(3)
'''
