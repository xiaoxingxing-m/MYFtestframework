# 设备类
import json
import logging

from commons.utils import connect_oracle, get_user_id


class Asset:
    def __init__(self, asset_id=None):
        self.asset_id = asset_id

    @staticmethod
    def get_all_asset_info():
        get_user_id()
        print('已经生成人员信息')
        logging.info('开始生成设备信息')
        file_path = 'D:\pycharm\MYFtestframework\\assertion_sql\基础sql\设备基本信息.txt'
        #打开查询设备的sql语句
        with open(file_path, 'r', encoding='utf-8') as file:
            sql = file.read()
        #打开人员 信息
        file_path2 = 'D:\pycharm\MYFtestframework\JSON\\USER_JSON\\user_id.json'
        with open(file_path2, 'r', encoding='utf-8') as file:
            json3 = json.load(file)
        #查询数据库中的设备信息
        with connect_oracle(sql) as results:
            modified_results = []
            for row in results:
                row_list = list(row)
                # print(row_list)
                id_strings = row_list[31:33]
                # print(id_strings)
                replaced_fields = []
                for id_str in id_strings:
                    if id_str:
                        ids = [user_id.strip() for user_id in id_str.split(',')]
                        usernames = []
                        for user_id in ids:
                            if user_id in json3:
                                usernames.append(json3[user_id]['用户名'])
                            else:
                                usernames.append(f"未知ID:{user_id}")  # 或保留原ID: user_id
                        replaced_fields.append(', '.join(usernames))
                        # print(usernames)
                    else:
                        replaced_fields.append('')
                # print(replaced_fields)
                row_list[31:33] = replaced_fields
                # print(row_list)
                modified_results.append(tuple(row_list))
        a = ['设备名称', '规格型号', '设备类型', '管理类型', '检修标准',
             '状态修标准', '是否状态修', '单位', '复杂系数JF', '复杂系数DF', '固资编号', '固资原值',
             '固资净值', '累计折旧', '设备状态', '设备状态变更时间', '报废日期', '制造厂家', '制造年月',
             '始用年月', '维修分公司', '维修车间', '维修班组', '所属分公司', '使用分公司', '所处车间',
             '所处班组', '安装部位', '安装日期', '所处具体位置', '操作工', '维修工', '是否绑定标准',
             '0~9类', 'rfid_code']
        result_dict = {}
        # print(modified_results)
        for row in modified_results:
            device_id = row[0]  # 设备编号作为键
            device_info = {}  # 存储设备信息的字典
            # 用 for 循环动态填充字段
            for field, value in zip(a, row[1:]):
                if value is None:
                    value = ''  # 替换 None 为空字符串
                device_info[field] = value
            result_dict[device_id] = device_info
        # print(result_dict)
        file_path = r'D:\pycharm\MYFtestframework\JSON\USER_JSON\设备基本信息.json'
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(json.dumps(result_dict, ensure_ascii=False, indent=4))  # ensure_ascii=False 支持中文
            print(f'设备信息已保存到 {file_path}')

    def get_asset_info(self):
        file_path = r'D:\pycharm\MYFtestframework\JSON\USER_JSON\设备基本信息.json'
        with open(file_path, 'r', encoding='utf-8') as file:
            json3 = json.load(file)
            return json3.get(self.asset_id)


# Asset().get_all_asset_info()
# a = Asset('266060001SX')
# print(a.get_asset_info())
