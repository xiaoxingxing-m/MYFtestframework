from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.get("http://172.16.80.101:8090/ptai/login.do")
driver.maximize_window()
ipt_username = (By.XPATH, '//*[@id="j_username$text"]')
# 输入密码
ipt_password = (By.XPATH, '//*[@id="j_password$text"]')
# 点击登录按钮
btn_login = (By.XPATH, '//*[@id="btnLogin"]')
driver.find_element(*ipt_username).send_keys('白应德')
driver.find_element(*ipt_password).send_keys('Sbgl.2023')
a = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, '//*[@id="btnLogin"]')))
a.click()
driver.find_element(By.XPATH, f"//span[@class='menu-text' and text()='项目管理']").click()
driver.find_element(By.XPATH, f"//span[@class='menu-text' and text()='年计划提报']").click()
time.sleep(2)
