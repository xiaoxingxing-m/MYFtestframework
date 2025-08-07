import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from POM.Base.Base_find_element import Find
from commons.utils import all_attributes


class Tree:
    def __init__(self, webdriver, start_element):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.start_element = start_element

    def el_tree(self):
        xpath = './/div[contains(@class,"el-tree") and @role="tree"]'
        el_tree_element = self.new_driver.find_e(By.XPATH, xpath, self.start_element)
        if el_tree_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 el_tree_element 元素")
        logging.info(f"提示信息 el_tree_element 属性:{all_attributes(el_tree_element)}")
        return el_tree_element

    #下拉树按钮
    def tree_node_button(self, name):
        xpath = f'.//span[text() = "{name}"]/parent::li[@class="el-select-dropdown__item"]/preceding-sibling::i[1]'
        tree_node_button_element = self.new_driver.find_e(By.XPATH, xpath, self.el_tree())
        if tree_node_button_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tree_node_button_element 元素")
        logging.info(f"tree_node_button_element 属性:{all_attributes(tree_node_button_element)}")
        tree_node_button_element.click()

    # 下拉树选择
    def tree_choose(self, name):
        xpath = f'.//span[text() = "{name}"]/parent::li[1]'
        tree_choose_element = self.new_driver.find_e(By.XPATH, xpath, self.el_tree())
        if tree_choose_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 tree_node_button_element 元素")
        logging.info(f"tree_choose_element 属性:{all_attributes(tree_choose_element)}")
        tree_choose_element.click()


    # # 显示左侧树数据
    # def tree_data(self):
    #     xpath = './/div[@class="el-tree el-tree--highlight-current"]'
    #     tree_data_element = self.new_driver.find_e(By.XPATH, xpath, self.overflow())
    #     xpath2 = './/span[@class="custom-tree-node"]/span'
    #     input_msgs_elements = tree_data_element.find_elements(By.XPATH, xpath2)
    #     if input_msgs_elements is None:
    #         logging.warning(f"tree_data_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到tree_data_element元素")
    #     c = [i.text for i in input_msgs_elements if i.text]
    #     return c