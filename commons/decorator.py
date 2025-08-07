import functools
import logging
import time


#性能装饰器，计算函数执行时长
def time_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        logging.info(
            f"Function：{func.__name__} took {end_time - start_time:.4f} seconds to execute")
        # print(f"Function：{func.__name__} took {end_time - start_time:.4f} seconds to execute")
        return result
    return wrapper


