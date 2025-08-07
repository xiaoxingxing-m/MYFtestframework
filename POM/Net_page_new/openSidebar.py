import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


# 左侧目录，上面的标签
class OpenSidebar:

    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)

    def sidebar_box(self):
        xpath = '//div[@class="openSidebar app-wrapper"]'
        sidebar_box = self.new_driver.find_e(By.XPATH, xpath)
        if sidebar_box is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 sidebar_box 元素")
        logging.info(f"sidebar_box 属性 class: {sidebar_box.get_attribute('class')}")
        return sidebar_box

    # 系统名称-个人信息
    def navbar(self):
        xpath = './/div[@class="navbar"]'
        sidebar_box = self.new_driver.find_e(By.XPATH, xpath, self.sidebar_box())
        if sidebar_box is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 sidebar_box 元素")
        logging.info(f"sidebar_box 属性 class: {sidebar_box.get_attribute('class')}")
        color = sidebar_box.value_of_css_property("color")
        background = sidebar_box.value_of_css_property("background-color")
        font_size = sidebar_box.value_of_css_property("font-size")
        print("元素的颜色是:", color)
        print("元素背景颜色是:", background)
        print("元素的字体大小是:", font_size)

    # 中间内容（系统名称下的内容）
    def container(self):
        xpath = './/div[@class="hasTagsView main-container"]'
        container_box_element = self.new_driver.find_e(By.XPATH, xpath, self.sidebar_box())
        if container_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 container_box_element 元素")
        logging.info(f"app_main_box_element 属性:{all_attributes(container_box_element)}")
        return container_box_element

    # 右侧main列表
    def app_main_box(self):
        xpath = '//section[@class="app-main"]'
        app_main_box_element = self.new_driver.find_e(By.XPATH, xpath, self.container())
        if app_main_box_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到app_main_box_element 元素")
        logging.info(f"app_main_box_element 属性:{all_attributes(app_main_box_element)}")
        return app_main_box_element

    #左侧目录模块
    def sidebar(self):
        xpath = './/div[1]'
        sidebar_element = self.new_driver.find_e(By.XPATH, xpath, self.container())
        if sidebar_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 sidebar_element 元素")
        logging.info(f"sidebar_element 属性 class: {sidebar_element.get_attribute('class')}")
        return sidebar_element

    def modules(self):
        xpath = './/div[@class="has-logo sidebar-container"]'
        module_element = self.new_driver.find_e(By.XPATH, xpath, self.sidebar())
        if module_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 module_element 元素")
        logging.info(f"sidebar_element 属性 class: {module_element.get_attribute('class')}")
        return module_element


    #列表页上方的标签
    def top_modules(self):
        xpath = './/div[@id="tags-view-container"]'
        top_modules_element = self.new_driver.find_e(By.XPATH, xpath, self.sidebar())
        if top_modules_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 module_element 元素")
        logging.info(f"sidebar_element 属性 class: {top_modules_element.get_attribute('class')}")
        return top_modules_element


    #模块
    def module(self, name):
        xpath = f'.//span[@class="menu-title" and text()= "{name}"]'
        module_element = self.new_driver.find_e(By.XPATH, xpath, self.sidebar())
        if module_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 module_element 元素")
        logging.info(f"sidebar_element 属性 class: {module_element.get_attribute('class')}")
        module_element.click()
