import json


class FieldAttribute:
    def __init__(self, data=None):
        self._data = None  # 使用私有属性存储数据
        if data:
            self.data = data  # 使用属性设置器

    @property
    def data(self):
        """
        设置data的值(设置实例属性值)，从json文件中获取字典
        通过 print(实例.data)   获得实例属性，为字典格式
        """
        return self.__data

    @data.setter
    def data(self, file_path):
        # Setter方法：接收JSON字符串并解析为字典
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                # json字典的值赋值给data
                self.__data = json.load(f)
        except FileNotFoundError:
            raise ValueError("文件路径不存在")
        except json.JSONDecodeError:
            raise ValueError("JSON文件内容格式不正确")

    def __repr__(self):
        return f'当前json内容为{self.data}'


# aaa = 'D:\pycharm\MYFtestframework\JSON\JSON_page2\设备基础管理\生产设备总账.json'
#
# fi = FieldAttribute(aaa)
# print(fi.data)
# print(FieldAttribute.data)
