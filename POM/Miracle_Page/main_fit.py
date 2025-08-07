# 列表页框
"""
-class="mini-fit"
---id="main-sidebar"  and class = mini-splitter-pane mini-splitter-pane1(左侧功能栏)
---class = mini-splitter-pane mini-splitter-pane1(右侧数据栏)
------class="mini-tabs-table"
"""
import logging
import time

from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


class MainFitNew:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        # self.main_fit_box = self.new_driver.find_e(By.XPATH, '//div[@class="mini-fit" and @id="fit-body"]')

    def main_fit_box(self):
        return self.new_driver.find_e(By.XPATH, '//div[@class="mini-fit" and @id="fit-body"]')

    # class="mini-splitter-pane mini-splitter-pane2"
    # 左侧目录栏
    def splitter_pane1(self):
        xpath = './/div[@id="main-sidebar"]'
        splitter_pane1_element = self.new_driver.find_e(By.XPATH, xpath, self.main_fit_box())
        if splitter_pane1_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 splitter_pane1_element 元素")
        logging.info(f"splitter_pane1_element 属性：{all_attributes(splitter_pane1_element)}")
        return splitter_pane1_element

    # class="mini-splitter-pane mini-splitter-pane2"
    # 右侧列表框（这个下面之后class="mini-tabs-table"，然后跳转到table类）
    def splitter_pane(self):
        xpath = './/div[@class="mini-splitter-pane mini-splitter-pane2"]'
        splitter_pane_element = self.new_driver.find_e(By.XPATH, xpath, self.main_fit_box())
        if splitter_pane_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 splitter_pane_element 元素")
        logging.info(f"splitter_pane_element 属性：{all_attributes(splitter_pane_element)}")
        return splitter_pane_element

    def main_tabs(self):
        xpath = './/div[@id="main-tabs"]'
        main_tabs_element = self.new_driver.find_e(By.XPATH, xpath, self.splitter_pane())
        if main_tabs_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 main_tabs_element 元素")
        logging.info(f"main_tabs_element 属性：{all_attributes(main_tabs_element)}")
        return main_tabs_element

    # 获取菜单栏
    def menu_class(self):
        xpath = './/div[@id="sidebar-menu"]'
        menu_element = self.new_driver.find_e(By.XPATH, xpath, self.splitter_pane1())
        if menu_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 menu_element 元素")
        return menu_element

    '''
    上面是获取元素
    下面是对元素的操作
    '''


    def menu_p(self,module_name):
        xpath = f".//span[@class='menu-text' and text()='{module_name}']/parent::a/parent::li[contains(@class,'has-children')]"
        menu_p_element = self.new_driver.find_e(By.XPATH, xpath, self.menu_class())
        if menu_p_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 menu_p_element 元素")
        logging.info(f"menu_p_element 属性：{all_attributes(menu_p_element)}")
        # print(f"menu_p_element 属性：{all_attributes(menu_p_element)}")
        return menu_p_element
    def menu_c(self,module_name):
        xpath = f".//span[@class='menu-text' and text()='{module_name}']/parent::a/parent::li[not(contains(@class,'has-children'))]"
        menu_c_element = self.new_driver.find_e(By.XPATH, xpath, self.menu_class())
        if menu_c_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 menu_c_element 元素")
        logging.info(f"menu_c_element 属性：{all_attributes(menu_c_element)}")
        return menu_c_element

    def choose_menu(self, module_name):
        module_names = module_name.split(',')
        # print('module_names',module_names)
        if len(module_name) == 1:
            self.menu_c(module_names[0]).click()
        else:
            for i in module_names[:-1]:
                # print( 'i',i)
                self.menu_p(i).click()
            self.menu_c(module_names[-1]).click()
    # 切换为左侧模块显示bt-left
    # 好使
    def menu_style(self):
        current_value = self.webdriver.execute_script("""return mf.menuStyle""")
        logging.info(f"当前 mf.menuStyle 的值: {current_value}")
        if current_value != 'bt-left':
            element1 = self.new_driver.find_e(By.XPATH, '//*[@id="user-text"]')
            ActionChains(self.webdriver).move_to_element(element1).perform()
            # 点击修改按钮
            self.new_driver.find_e(By.XPATH, '//*[@id="user-cfg"]/span').click()
            time.sleep(1)
            # 切换到修改密码弹出框iframe
            new_frame = self.new_driver.find_e(By.XPATH, '//div[@class="mini-panel-body"]/iframe')
            self.webdriver.switch_to.frame(new_frame)
            self.new_driver.find_e(By.XPATH, '//div[@class="theme-item"]//input[@value="bt-left"]').click()
            # self.new_driver.webdriver.switch_to.default_content()
            # 需要考虑需要返回主iframe吗
        else:
            logging.info(f'当前页面的menu_style为{current_value}')
            pass
