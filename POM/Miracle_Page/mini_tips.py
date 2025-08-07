#提示信息
#-class="mini-tips mini-tips-danger"（提示信息  --无法删除）
#-class="mini-tips mini-tips-warning" (保存成功)
import logging

from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.decorator import time_decorator


#提示信息
class TipMessageNew:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
    @time_decorator
    def get_reminder_msg(self):
        self.webdriver.switch_to.default_content()
        xpath = "//div[starts-with(@class,'mini-tips') and contains(@style, 'display: block')]"
        start_element = self.new_driver.find_e(By.XPATH,xpath)
        if start_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            return None
        logging.info(f"成功获取到mini-tips_element元素")
        logging.info(f"mini-tips_element属性：{start_element.get_attribute('class')}")
        logging.info('返回switch_to.default_content')
        logging.info('开始页面解析')
        element_html = start_element.get_attribute('innerHTML')
        logging.info('完成页面解析')
        soup = BeautifulSoup(element_html, 'lxml')
        table = soup.find('table')
        rows = table.find("tr")
        msg = rows.get_text()
        # 存在提示内容换行的情况，需要进行处理
        msg = msg.replace('\n', '')
        return msg