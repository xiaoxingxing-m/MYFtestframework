import pytest
import os

from POM.project.BaseAsset import Asset
from commons.utils import create_user_json



# allure_dir = r"D:\pycharm\MYFtestframework\\report\\alluredir_report"
# if os.path.exists(allure_dir):
#     pass
# else:
#     os.system(f'rmdir /s /q {allure_dir}')
# #
# # # 将数据库的人员，初始化为json文件
# # create_user_json()
# #
# #
# # # 初始化设备信息
# # Asset.get_all_asset_info()
#
# # 执行测试用例
# pytest.main(["-v", "test_case/test_login.py"])


# # #执行命令
# os.system('allure generate report -o report/html -c D:\pycharm\MYFtestframework\\report\\alluredir_report' )
os.system('allure generate report/alluredir_report -o report/html  --clean')