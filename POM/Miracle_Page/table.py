import logging

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from POM.Base.Base_find_element import Find
from POM.Miracle_Page.listform import ListFormNew


from commons.utils import all_attributes
from log.Log_Configuration import configure_logging

configure_logging()
class TableNew:
    def __init__(self, webdriver, parent_element=None):
        self.webdriver = webdriver
        self.new_driver = Find(webdriver)
        self.parent_element = parent_element

    def table(self):
        xpath = './/table'
        table_element = self.new_driver.find_e(By.XPATH, xpath, self.parent_element)
        if table_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 table_element 元素")
        logging.info(f"table_element 属性：{all_attributes(table_element)}")
        # print(f"table_element 属性：{all_attributes(table_element)}")
        return table_element

    def tbody(self):
        xpath = './/tbody'
        tbody_element = self.new_driver.find_e(By.XPATH, xpath, self.table())
        if tbody_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"tbody_element 属性：{all_attributes(tbody_element)}")
        return tbody_element

    #最后一个tr是按钮栏
    def button_tr(self):
        xpath = './/tr[last()]'
        button_tr_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
        if button_tr_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"button_tr_element 属性：{all_attributes(button_tr_element)}")
        return button_tr_element

    '''
    用于下拉树table（class="mini-grid-table"）
    '''

    # 针对树状数据的操作，点击展开树按钮
    def tree_node_icon(self, text):
        xpath = f'.//span[contains(@class, "mini-tree-nodetext") and text() = "{text}"]/parent::span/preceding-sibling::a[1]'
        tree_node_icon_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
        if tree_node_icon_element is None:
            logging.warning(f"table方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到table元素")
        logging.info(f"tr_element 属性：{all_attributes(tree_node_icon_element)}")
        x_p = f'//span[contains(@class, "mini-tree-nodetext") and text() = "{text}"]/parent::span/parent::div'
        x_p_element = self.new_driver.find_e(By.XPATH, x_p, self.tbody())
        logging.info(x_p_element.get_attribute('class'))
        if x_p_element.get_attribute('class') == 'mini-tree-nodetitle mini-tree-expand mini-tree-parentNode':
            logging.info('列表已展开')
        else:
            tree_node_icon_element.click()

    # 点击树数据
    #多选框的树table，需要找到上面兄弟span标签
    def tree_node_text_old(self, text):
        # class ="mini-tree-nodeshow”> == $0
        # < span id = "mini-71$checkbox$61"  class ="mini-tree-checkbox" （勾选框，有可能没有）
        # < span class ="mini-tree-nodetext" > 辅修
        #判断上面的兄弟 是一个都选框吗？
        xpath = f'.//span[contains(@class, "mini-tree-nodetext") and text() = "{text}"]/preceding-sibling::span'
        tree_node_text_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
        if tree_node_text_element is None:
            print(f"没有找到勾选框，直接点击文本")
            logging.warning(f"tree_node_text方法未能找到元素: {xpath}")
            #如果不是多选框，则直接点击mini-tree-nodetext就可以
            xpath = f'.//span[@class="mini-tree-nodetext" and text() = "{text}"]'
            tree_node_text_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
            tree_node_text_element.click()
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到table元素")
        logging.info(f"tr_element 属性：{all_attributes(tree_node_text_element)}")
        #如果上面的兄弟不是一个勾选框，则直接点击这个文本
        tree_node_text_element.click()

    def tree_node_text(self, text):
        # 定位文本节点
        xpath = f'.//span[contains(@class, "mini-tree-nodetext") and text() = "{text}"]'
        tree_node_text_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
        logging.info(f"成功获取到table元素")
        logging.info(f"tr_element 属性：{all_attributes(tree_node_text_element)}")

        try:
            # 尝试定位上方的兄弟节点（勾选框）
            checkbox_xpath = './preceding-sibling::span[contains(@class, "mini-tree-checkbox")][1]'
            checkbox_element = tree_node_text_element.find_element(By.XPATH, checkbox_xpath)
            # 找到勾选框则点击
            logging.info("找到上方的勾选框兄弟节点，执行点击")
            checkbox_element.click()
        except NoSuchElementException:
            # 找不到勾选框则直接点击文本
            logging.info("未找到勾选框兄弟节点，直接点击文本")
            tree_node_text_element.click()


    def combotree_choose(self,text):
        text_list = text.split(',')
        logging.info(f'转换后的列表为： {text_list}')
        logging.info(f'转换后的列表长度为：{len(text_list)}')
        if len(text_list) == 1:
            logging.info('正在执行直接选择文本功能')
            self.tree_node_text(text)
        else:
            logging.info('正在执行点击展开功能')
            for i in text_list[:-1]:
                self.tree_node_icon(i)
            self.tree_node_text(text_list[-1])

    '''
    用于下拉列表table
    dropdown_table(class="mini-listbox-items")
    tr id="mini-97$0" class="mini-listbox-item"
    --td class="mini-listbox-checkbox"(多选的选择框)
    ---input id="mini-97$ck$0" type="checkbox"
    --td class style 待自我总结   （都选文本，自动会勾选到选择框）
    '''


    def dropdown_tr_attributes(self, data):
        xpath = f'.//td[text()="{data}"]/parent::tr'
        # xpath = f'.//td[text()="{data}"]'
        dropdown_tr_element = self.new_driver.find_e(By.XPATH, xpath, self.table())
        if dropdown_tr_element is None:
            logging.warning(f"未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到 dropdown_tr_element 元素")
        # print(xpath)
        # print(f"成功获取到 dropdown_tr_element 元素")
        # print(f"dropdown_tr_element 属性：{all_attributes(dropdown_tr_element)}")
        logging.info(f"dropdown_tr_element 属性：{all_attributes(dropdown_tr_element)}")
        return dropdown_tr_element

    def combobox_choose(self, texts):
        texts = texts.split(',')
        for text in texts:
            tr_class_attribute =all_attributes(self.dropdown_tr_attributes(text))
            if 'mini-listbox-item-selected' in tr_class_attribute:
                print(f"数据已经已经被选择")
            else :
                self.dropdown_tr_attributes(text).click()
            # self.dropdown_tr_attributes(text).click()


    '''
    list_from选择数据
    '''
    # 按照文本内容选择数据（下拉list）
    def list_choose_text(self, text):
        xpath = f'.//td[text()="{text}"]'
        tr_element = self.new_driver.find_e(By.XPATH, xpath, self.table())
        logging.info(f'table_class属性 class属性：{tr_element.get_attribute("class")}')
        tr_class = tr_element.get_attribute("class")
        logging.info(f'tr_class的值为：{tr_class}')
        if 'mini-grid-row-selected' or 'mini-listbox-item-selected' in tr_class:
            logging.info(f"数据已经已经被选择")
            pass
        else:
            logging.info(f"数据没有被选择")
            td_element = self.new_driver.find_e(By.XPATH, './td[3]', tr_element)
            logging.info(f"td_element属性 class属性：{td_element.get_attribute('class')}")
            logging.info(f"tr_element 属性：{all_attributes(tr_element)}")
            td_element.click()

    def choose_row01(self):
        tr_xpath = './/tr[contains(@class, "mini-grid-row") and @id][1]'
        tr_element = self.new_driver.find_e(By.XPATH, tr_xpath, self.table())
        logging.info(f'table_class属性 class属性：{tr_element.get_attribute("class")}')
        tr_class = tr_element.get_attribute("class")
        logging.info(f'tr_class的值为：{tr_class}')
        if 'mini-grid-row-selected' in tr_class:
            logging.info(f"数据已经已经被选择")
            pass
        else:
            logging.info(f"数据没有被选择")
            td_element = self.new_driver.find_e(By.XPATH, './td[3]', tr_element)
            logging.info(f"td_element属性 class属性：{td_element.get_attribute('class')}")
            logging.info(f"td_element属性 id属性：{td_element.get_attribute('id')}")
            td_element.click()

    # 用于客车项目，即使有selected  也无法选定的情况
    def choose_row01_new(self):
        tr_xpath = './/tr[contains(@class, "mini-grid-row") and @id][1]'
        tr_element = self.new_driver.find_e(By.XPATH, tr_xpath, self.table())
        tr_element.click()

    # 针对没有查看按钮的数据，需要双击数据进入
    def row01_element(self):
        tr_xpath = './/tr[contains(@class, "mini-grid-row") and @id][1]'
        tr_element = self.new_driver.find_e(By.XPATH, tr_xpath, self.table())
        return tr_element


    def row01_element_new(self):
        tr_xpath = './/tr[contains(@class, "mini-grid-row") and @id][1]//td[@class="mini-grid-cell  mini-checkcolumn "]//span[@class="mini-grid-checkbox"]'
        tr_element = self.new_driver.find_e(By.XPATH, tr_xpath, self.table())
        return tr_element

    # 针对非树状数据用来判断第一行是否有数据
    def tr_03(self):
        table = self.table()
        rows = table.find_elements(By.TAG_NAME, 'tr')
        # print(f'当前页面的tr行数为{len(rows)}')
        # print(f'row:{rows}')
        if len(rows) == 1:
            return False
        elif len(rows) == 2:
            second_row = rows[1]
            logging.info(f'获取第二个tr标签的class属性：{second_row.get_attribute("class")}')
            logging.info(f'获取第二个tr标签的id属性：{second_row.get_attribute("id")}')
            second_row_class = second_row.get_attribute("class")
            if not second_row_class:
                logging.info("找到第二个没有 class 属性的 <tr> 元素，有数据")
                return False
            else:
                return True
        else:
            return True

    '''
    查询table
    '''
    #按钮（下拉按钮，弹出框按钮）
    def list_pop_button(self, field_id):
        xpath = f'.//span[@id="{field_id}"]//span[@class="mini-buttonedit-button mini-buttonedit-trigger" ]'
        pop_up_button_element = self.new_driver.find_e(By.XPATH, xpath, self.table())
        if pop_up_button_element is None:
            logging.warning(f"pop_up_button_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"pop_up_button_element 属性: {all_attributes(pop_up_button_element)}")
        pop_up_button_element.click()


    # 获取文本框  class="mini-buttonedit-border"  class="mini-textbox-border"
    # def list_textbox(self, field_id):
    #     xpath = f'.//span[@id="{field_id}"]//input'
    #     textbox_element = self.new_driver.find_e(By.XPATH, xpath, self.table())
    #     # logging.info(f"textbox_element：{field_id}是否可见：{textbox_element.is_displayed()}")
    #     # logging.info(f"textbox_element：{field_id}是否可用：{textbox_element.is_enabled()}")
    #     if textbox_element is None:
    #         logging.warning(f"textbox_element方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"textbox_element 属性: {all_attributes(textbox_element)}")
    #     return textbox_element

    # 获取这个输入框的属性
    # def input_box_properties(self,field_id):
    #     xpath = f'.//span[@id="{field_id}"]'
    #     input_box_properties_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
    #     if input_box_properties_element is None:
    #         logging.warning(f"input_box_properties方法未能找到元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到 input_box_properties_element 元素")
    #     logging.info(f"input_box_properties_element 属性: {all_attributes(input_box_properties_element)}")
    #     return all_attributes(input_box_properties_element)

    '''
    移动元素用
    '''
    #用于移动元素
    def move_element_new(self,field_id):
        xpath = f'.//tr[2]'
        tr02_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
        xpath2 = './/td'
        td_elements = tr02_element.find_elements(By.XPATH,xpath2)
        for index, td in enumerate(td_elements, start=1):
            children = td.find_elements(By.XPATH, './*')#判断是否有子集
            if children:
                xpath3 = './/span'
                span_element = self.new_driver.find_e(By.XPATH, xpath3, td)
                all_attrs = all_attributes(span_element)
                if field_id == all_attrs.get('id'):
                    return int(index)  # 返回匹配的 td 索引（从 1 开始）


    def slider(self, field_id):
        num = self.move_element_new(field_id)
        xpath = f'.//tr[1]//td[{num}]'
        logging.info(f"slider的xpath内容为:{xpath}")
        list_form=ListFormNew(self.webdriver)
        rows_content= list_form.rows_content()
        slider_element = self.new_driver.find_e(By.XPATH, xpath, rows_content)
        if slider_element is None:
            logging.warning(f"slider_element方法未能找到元素: {xpath}")
            raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
        logging.info(f"成功获取到slider_element元素")
        logging.info(f"slider_element属性：{slider_element.get_attribute('id')}")
        return slider_element

    def move_to_element(self, field_id):
        slider = self.slider(field_id)
        self.new_driver.webdriver.execute_script(
            "arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", slider)
        # self.webdriver.execute_script(
        #     "arguments[0].scrollIntoViewIfNeeded(true);",  # 使用更高效的滚动方式
        #     slider)

    '''
    修改口令弹出框
    table  id="edit-form" 保存按钮
    '''
    # 按钮
    # def table_button(self):
    #     xpath = f'.//a[@class="mini-button mini-button-success"]'
    #     edit_form_element = self.new_driver.find_e(By.XPATH, xpath, self.tbody())
    #     if edit_form_element is None:
    #         logging.warning(f"未能找到edit_form元素: {xpath}")
    #         raise NoSuchElementException(f"🚀🚀元素未找到：{xpath}.")
    #     logging.info(f"成功获取到edit_form元素")
    #     logging.info(f"edit_form属性：{edit_form_element.get_attribute('class')}")
    #     logging.info(f"edit_form属性：{edit_form_element.get_attribute('id')}")
    #     edit_form_element.click()


