import logging
from selenium.common import TimeoutException, StaleElementReferenceException, NoSuchElementException, WebDriverException

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Find:
    def __init__(self, webdriver):
        """
        :param webdriver:  WebDriver
        """
        # print("传入的 webdriver 类型:", type(webdriver))  # 调试输出
        self.webdriver = webdriver

    def find_e(self, fangshi, zhi, parent_element=None):
        """
        通用方法：定位元素（支持全局或父元素上下文）
        :param fangshi: 定位方式，如 By.XPATH, By.ID 等
        :param zhi: 定位值，如 "//div", "id=example" 等
        :param parent_element: 可选，父元素（如果提供，则在父元素中查询）
        """
        # print(f'11parent_element={parent_element}')
        try:
            if parent_element:
                # 在父元素中查询子元素
                # print(f'22parent_element={parent_element}')
                # print(f"正在尝试在父元素上下文中查找元素: {zhi} (定位方式: {fangshi})")
                element = WebDriverWait(self.webdriver, 10).until(
                    lambda d: parent_element.find_element(fangshi, zhi)
                    if parent_element.find_elements(fangshi, zhi) else None)
            else:
                # 全局查询
                # print(f"正在尝试全局查找元素: {zhi} (定位方式: {fangshi})")
                element = WebDriverWait(self.webdriver, 10).until(
                    EC.presence_of_element_located((fangshi, zhi))
                )
            return element
        # StaleElementReferenceException
        except TimeoutException:
            logging.error(f"🚀🚀❌❌超时，无法定位到 {zhi} 元素")
        except StaleElementReferenceException:
            logging.error(f"🚀🚀❌❌元素已失效，无法定位到 {zhi} 元素")
        except NoSuchElementException:
            logging.error(f"🚀🚀❌❌未找到元素，无法定位到 {zhi} 元素")
        except WebDriverException as e:
            logging.error(f"🚀🚀❌❌WebDriver异常，无法定位到 {zhi} 元素: {e}")
        except Exception as e:
            logging.error(f"❌❌发生未知错误: {e}")
        return None

    # 在第一级元素下查找第二级元素
    # child_element = WebDriverWait(new_driver, 10).until(
    #     EC.presence_of_nested_element_located((By.CLASS_NAME, "child-class"), parent_element)
    # )

    def send_keys(self, fangshi, zhi, name):
        element = self.find_e(fangshi, zhi)
        if element is not None:
            element.clear()
            element.click()
            element.send_keys(name)
        else:
            logging.error(f"由于通过{fangshi}方式无法定位到{zhi}元素,无法输入内容\"{name}\"")

    @staticmethod
    def element_send_keys(element, name):
        if element is not None:
            element.clear()
            element.click()
            element.send_keys(name)
        else:
            logging.error(f"element无法查询到,无法输入内容\"{name}\"")

    def all_clear(self, fangshi, zhi):
        """
        功能：清空文本内容，点击保存获取提示信息
        :param zhi:
        :param fangshi:
        :return:
        """
        a = self.find_e(fangshi, zhi)
        # 如果是只读属性，去掉只读属性，然后清空文本
        if a.get_attribute("readonly"):
            self.webdriver.execute_script("arguments[0].removeAttribute('readonly')", a)
            a.clear()
        else:
            a.clear()

    def clear_pop(self, field_id):
        textbox_id = f'{field_id}$text'
        js_script = f"document.getElementById('{textbox_id}').value = '';"
        self.webdriver.execute_script(js_script)

