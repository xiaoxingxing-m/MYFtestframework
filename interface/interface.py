from abc import abstractmethod, ABCMeta


# 页面字段属性接口
class IField(metaclass=ABCMeta):
    # 获取列表页字段
    @abstractmethod
    def list_field(self):
        """Return {字段名称: [字段ID, 输入类型, 字段日期格式,位于第几列]}."""
        pass

    # 获取必填字段
    @abstractmethod
    def required_field(self):
        """Return {字段名称: [字段ID, 输入类型}."""
        pass

    # 获取编辑页可以编辑的所有字段
    @abstractmethod
    def edit_field(self):
        """Return {字段名称: [字段ID, 输入类型}."""
        pass

    # 获取编辑页只读字段ID
    @abstractmethod
    def read_field(self):
        """Return {字段名称: 字段ID}"""
        pass


# 使用哪一个json的简单工厂
class IFieldFactory(metaclass=ABCMeta):
    @abstractmethod
    def load_field_json(self, *json_path):
        pass


# 页面抽象类（这个页面需要BasePage和Basefield2个实例对象）
class IPageFactory(metaclass=ABCMeta):
    @abstractmethod
    def basepage(self, driver):
        pass

    @abstractmethod
    def basefield(self, *json_path):
        pass


