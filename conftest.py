import logging
from datetime import datetime
import json
import pytest
from selenium import webdriver
from selenium.common import WebDriverException
# 通过fixture实现前后置的处理

with open('config.json') as f:
    config = json.load(f)
# print( config)
@pytest.fixture
def driver():
    return webdriver.Chrome()

@pytest.fixture
def login_driver():
    driver = webdriver.Chrome()
    # driver.get("http://172.16.80.101:8090/ptai/login.do")
    driver.get(config['test_url'])
    driver.maximize_window()
    # return new_driver
    yield driver  # ⚠️ 关键：分割 setup 和 teardown
    driver.quit()  # 测试函数执行完毕后自动关闭,确保在测试结束后调用 new_driver.quit()，以避免资源泄漏


@pytest.fixture
def login_driver_new():
    driver = None
    # url = "http://172.16.80.101:8090/ptai/login.do"
    url = config['test_url']
    try:
        driver = webdriver.Chrome()
        driver.get(url)
        driver.maximize_window()
        logging.info(f"✅ 成功打开：{url}")
        yield driver
    except WebDriverException as e:
        logging.error(f"❌🚀🚀❌ 无法访问：{url} - 请检查网络连接或URL是否正确")
        logging.error(f'具体报错内容：\n{e}')
    except Exception as e:
        logging.error(f"❌🚀🚀❌ 无法访问：{url} - 发生未知错误: {e}")
    finally:
        if driver:
            driver.quit()

@pytest.fixture(scope='module')
def login_driver_m():
    driver = None
    url = "http://172.16.80.101:8090/ptai/login.do"
    try:
        driver = webdriver.Chrome()
        driver.get(url)
        driver.maximize_window()
        logging.info(f"✅ 成功打开：{url}")
        yield driver
    except WebDriverException as e:
        logging.error(f"❌🚀🚀❌ 无法访问：{url} - 请检查网络连接或URL是否正确")
        logging.error(f'具体报错内容：\n{e}')
    except Exception as e:
        logging.error(f"❌🚀🚀❌ 无法访问：{url} - 发生未知错误: {e}")
    finally:
        if driver:
            driver.quit()


#使用钩子包装器获取报告对象
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # 获取默认报告
    outcome = yield
    # 表示测试执行后生成的结果报告（`TestReport`对象）
    report = outcome.get_result()

    # item 代表当前执行的测试用例，funcargs 是测试用例使用的所有 fixture（夹具）的字典
    # driver = item.funcargs.get('login_driver_new')
    driver = None
    for fixture_name in ['login_driver_new', 'driver', 'browser', 'webdriver']:
        driver = item.funcargs.get(fixture_name)
        if driver is not None:
            break
    # 仅关注测试执行阶段
    if report.when == "call" and driver is not None:
        # 方式1：使用 report.failed
        if report.failed:
            print(f"测试失败 (report): {item.name}")
            if driver:
                screenshot_path = fr"D:\pycharm\MYFtestframework\图片\{datetime.now().strftime('%Y%m%d_%H%M%S')}_{item.name}.png"
                driver.save_screenshot(screenshot_path)
                print(f"用例失败的图片存储在: {screenshot_path}")
        # 方式2：使用 call.excinfo (等效但更直接)
        if call.excinfo is not None:
            print(f"失败页面: {driver.current_url}")
            print(f"测试失败 (call.excinfo)的用例名称: {item.name}")
            # print(f"测试在执行阶段失败，异常类型: {call.excinfo.type}")
            print(f"测试在执行阶段失败，异常类型: {call.excinfo.typename}")
            print(f"异常信息: {call.excinfo.value}")
            duration = call.stop - call.start
            print(f"测试执行时间: {duration} 秒")
        # 更精确的失败类型判断
        if report.outcome == "failed":
            print("断言失败")
        elif report.outcome == "error":
            print("执行错误（如代码异常）")


'''
request.node.name 的含义
request: pytest 内置的 fixture，提供测试请求的上下文信息
request.node: 当前测试节点对象（代表测试用例）
request.node.name: 当前测试用例的名称（如 test_login）
request 是 fixture，只在测试函数或 fixture 中自动可用
正确的替代方案
使用 item 对象代替 request.node：
在 pytest 架构中：
request.node === item（在钩子上下文中）
两者都代表当前测试用例（测试项）'''


'''
【`call` 对象】
call 参数只在 pytest_runtest_makereport 钩子中可用
在 pytest 的 pytest_runtest_makereport 钩子中，
call 参数是一个 _pytest.runner.CallInfo 对象，它包含了关于当前测试调用（test call）的详细信息。

call 参数的主要属性和用途：
call.excinfo:
如果测试调用引发了异常，excinfo 将包含一个 _pytest._code.ExceptionInfo 对象
你可以通过它获取异常类型、值和回溯信息

call.start 和 call.stop:
记录测试调用的开始和结束时间（以时间为戳）
可以用于计算测试执行时间

call.when:
表示测试调用的阶段，可能是：
"setup" - 测试设置阶段
"call" - 测试执行阶段（主要测试逻辑）
"teardown" - 测试清理阶段

call.result:
测试调用的返回值（如果测试函数有返回值）
'''


'''
【`report` 对象】
**关键属性**：
- `when`: 同样表示阶段（"setup", "call", "teardown"）
- `outcome`: 字符串，表示该阶段的结果（"passed", "failed", "skipped"）
- `failed`: 布尔值，如果该阶段失败则为`True`（等价于`outcome == "failed"`）
- `longrepr`: 如果失败，包含详细的错误信息（可以是字符串、元组或自定义对象）
- `excinfo`: 与`call.excinfo`类似，但它是报告中的异常信息（注意：在teardown阶段，报告中的`excinfo`可能来自teardown本身，而不是测试函数）
'''

#使用钩子包装器（`hookwrapper=True`）时，通过 `outcome.get_result()` 得到 `report` 对象，然后使用 `report.failed`。
# # - `report.failed` 是一个布尔值，简单表示是否失败。
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     # 获取测试结果
#     outcome = yield
#     report = outcome.get_result()
#
#     # 将失败状态存储到测试项的自定义属性中
#     if report.when == "call" and report.failed:
#         item.failed = True  # 自定义属性标记失败
#     else:
#         item.failed = False
#
# # 直接定义 `pytest_runtest_makereport` 时，参数是 `item, call`，我们可以直接访问 `call.excinfo`。
# #  `call.excinfo` 包含了详细的异常信息（如异常类型、堆栈跟踪等），适用于需要记录详细错误信息的场景
# def pytest_runtest_makereport2(item, call):
#     # call.when 表示当前阶段
#     # setup：测试前置准备阶段
#     # call：实际测试用例执行阶段
#     # teardown：测试清理阶段
#     if call.when == "call":  # 仅关注测试执行阶段
#         # 判断当前用例是否失败
#         if call.excinfo is not None:
#             print(f"测试失败: {item.name}")
#             # 这里可以添加失败处理（如截图、日志）
#         else:
#             print(f"测试通过: {item.name}")


# @pytest.fixture
# def login_driver_p(request):
#     driver = None
#     url = "http://172.16.80.101:8090/ptai/login.do"
#     try:
#         # 初始化 WebDriver
#         driver = webdriver.Chrome()
#         driver.get(url)
#         driver.maximize_window()
#         logging.info(f"✅ 成功打开：{url}")
#         def fin():
#             if request.session.testsfailed > 0:  # 检查是否有测试失败
#                 screenshot_path = fr"D:\pycharm\MYFtestframework\图片\{datetime.now().strftime('%Y%m%d_%H%M%S')}_{request.node.name}.png"
#                 driver.save_screenshot(screenshot_path)
#                 print(f"用例失败的图片存储在: {screenshot_path}")
#             driver.quit()
#         request.addfinalizer(fin)
#         yield driver
#     except Exception as e:
#         logging.error(f"❌🚀🚀❌ 无法访问：{url} - 发生未知错误: {e}")
#         if driver:
#             driver.quit()
#         raise  # 重新抛出异常，确保测试失败