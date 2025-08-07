"""
import psutil
# 获取虚拟内存信息
memory = psutil.virtual_memory()
print(f"总内存: {memory.total / (1024**3):.2f}GB")
print(f"已用内存:{memory.used / (1024**3):.2f}GB")
print(f"可用内存:{memory.available / (1024**3):.2f}GB")
print(f"内存使用率:{memory.percent}%")
# 获取交换空间信息
swap = psutil.swap_memory()
print(f"总交换空间:{swap.total / (1024**3):.2f}GB")
print(f"已用交换空间:{swap.used / (1024**3):.2f}GB")
print(f"空闲交换空间:{swap.free / (1024**3):.2f}GB")
print(f"交换空间使用率:{swap.percent}%")


"""
# from locust import HttpUser, task, between
#
# def add(* args, **kwargs):
#     print('add')
#
# #创建Myuser用户（真实的用户）
# class MyUser(HttpUser):
#     #每个task间隔1~2秒
#     wait_time = between(1, 3)
#     tasks = [add]
#
#     #taskset用户行为
#     #注册、登录、更新个人资料、浏览数据、和系统交互
#     @ task
#     def test_001(self):
#         resp = self.client.get("http://172.16.80.101:8090/ptai/main.do")
#         assert resp.status_code == 200
