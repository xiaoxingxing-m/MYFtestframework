# import requests
#
# response = requests.post(
#     "http://172.16.80.36:8088/job/GD-erms/build?token=erms-82783353",
#     auth=('jenkins', '11628109e30388a1c53c3a013a46c7e2e8')
# )
# print("Status Code:", response.status_code)
# 收到 201 状态码是 Jenkins API 触发的成功响应，表示您的脚本已正确配置并成功触发了构建任务
import json

with open('..\config.json') as f:
    config = json.load(f)
print( config['test_url'])