# import logging
# from logging.handlers import TimedRotatingFileHandler
# import sys
# '''
# 使用 logging.basicConfig 来配置日志，包括日志级别、格式、日期格式和处理器。
# logging.FileHandler("test.log"): 将日志输出到文件 test.log。
# logging.StreamHandler(): 可选，将日志同时输出到控制台。
# '''
# # 设置日志
# logging.basicConfig(
#     level=logging.DEBUG,  #输出info以上的日志
#     format='%(asctime)s - %(filename)s[line:%(lineno)d] - 调用的函数：%(funcName)s - %(levelname)s - %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S',
#     # filename='D:\pycharm\PythonProjectptai\log\Log_filetest.log',
#     handlers=[
#         logging.FileHandler("D:\pycharm\MYFtestframework\log\Log_filetest.log",mode='a',encoding='utf-8'),  # 输出到文件
#         # logging.StreamHandler()  # 同时输出到控制台（可选）
#         logging.StreamHandler(stream=sys.stdout)
#     ]
# )
# # 确保StreamHandler的级别是DEBUG
# logging.getLogger().handlers[1].setLevel(logging.DEBUG)

import logging
from logging.handlers import TimedRotatingFileHandler
import sys


def configure_logging():
    logging.basicConfig(
        level=logging.INFO,  # 输出DEBUG以上的日志 INFO
        format='%(asctime)s - %(filename)s[line:%(lineno)d] - 调用的函数：%(funcName)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.FileHandler(r"D:\\pycharm\\MYFtestframework\\log\\Log_filetest.log", mode='a', encoding='utf-8'),
            logging.StreamHandler(stream=sys.stdout)
        ]
    )
    # 确保StreamHandler的级别是DEBUG
    # logging.getLogger().handlers[1].setLevel(logging.INFO)


# 调用配置函数
configure_logging()
# print(len(logging.getLogger().handlers))

# def log_configuration(param):
#     """
#     :param log_name:
#     :return:
#     """
#     c = param+10
#     logging.info(f'c的值为：{c}')
#     return c
#
# c = log_configuration(5)

# #通过 logging.getLogger(name) 获取或创建 Logger 实例。
# log = logging.getLogger('ptai')
# #日志级别决定了 Logger 实例本身会处理哪些级别的日志消息。例如，只有 INFO 级别及以上的日志消息会被这个 Logger 实例处理。
# log.setLevel(logging.INFO)
# #传教日志格式对象
# formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
# #创建控制台对象
# sh = logging.StreamHandler()
# #设置控制台日志格式
# sh.setLevel(logging.INFO)
# sh.setFormatter(formatter)
# #将控制台对象添加到日志Handler对象中
# log.addHandler(sh)
#
#
# #创建文件对象
# fh = logging.FileHandler('D:\pycharm\PythonProjectptai\log\Log_filetest.log',mode='a',encoding='utf-8')
# fh.setLevel(logging.INFO)
# fh.setFormatter(formatter)
# log.addHandler(fh)
#
#
# # 创建一个 TimedRotatingFileHandler 实例
# th = TimedRotatingFileHandler(
#     filename='D:\\pycharm\\PythonProjectptai\\log\\Log_filetest.log',  # 日志文件的路径
#     when='midnight',  # 轮转时间间隔，'midnight' 表示每天午夜
#     interval=1,  # 间隔的数量，1 表示每天
#     backupCount=7,  # 保留的旧日志文件的最大数量
#     encoding='utf-8'  # 日志文件的编码
# )
#
# # 通常你会将这个 handler 添加到一个 logger 中
# logger = logging.getLogger('my_logger')
# logger.setLevel(logging.DEBUG)  # 设置日志级别
# logger.addHandler(th)
#
# class LogUtils:
#     def __init__(self, log_name=None):
#         self.log_name = log_name
#         self.logger = logging.getLogger(self.log_name)
#         self.logger.setLevel(logging.INFO)
#         formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
#         # 创建控制台对象
#         self.sh = logging.StreamHandler()
#         self.sh.setLevel(logging.INFO)
#         self.sh.setFormatter(formatter)
#
#         self.fh = logging.FileHandler('D:\pycharm\PythonProjectptai\log\Log_filetest.log', mode='a', encoding='utf-8')
#         self.fh.setLevel(logging.INFO)
#         self.fh.setFormatter(formatter)
#
#         self.logger.addHandler(self.fh)
#         self.logger.addHandler(self.sh)
#
#         #围栏保证日志不重复打印
#         self.sh.close()
#         self.fh.close()
#
#     def get_log(self):
#         return self.logger
#
# logger = LogUtils().get_log()