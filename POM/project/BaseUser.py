# 创建一个User类，用来管理登录系统的用户
import json
import logging

from commons.decorator import time_decorator
from commons.utils import connect_oracle


class User:
    def __init__(self, dept=None, role=None):
        self.dept = dept  # 部门 一定要用ID，因为有重复的name
        self.role = role  # 角色

    @property  # 属性访问器，可以直接通过对象.dept访问到属性
    def dept(self):
        return self._dept

    @dept.setter
    def dept(self, value):
        if not isinstance(value, str):
            raise TypeError(f'输入的<{value}>不是字符串类型')
        self._dept = value  # 通过类型检查后，可以为self.__name赋值

    @property  # 属性访问器，可以直接通过对象.role访问到属性
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        if not isinstance(value, str):
            raise TypeError(f'输入的<{value}>不是字符串类型')
        self._role = value  # 通过类型检查后，可以为self.__name赋值

    # 调试用：print(user1)打印实例的内容
    def __repr__(self):
        return f"当前输入的dept={self._dept}, role={self._role}"

    # 用来查询唯一角色的用户
    def all_user(self):
        sql = f'''select u.login_name,
       (select wm_concat(distinct rt.role_name)
          from mf_ref_user_role rut, mf_rbac_role rt
          where rut.role_id = rt.role_id
           and rut.user_id = u.user_id
           and f_get_isleaf_role(rt.role_id) = 1) as role_name
           from mf_user u where not exists 
               (select 1 from mf_ref_user_role ru, mf_rbac_role r where r.role_name <> '{self._role}' 
               and ru.role_id = r.role_id 
               and f_get_isleaf_role(ru.role_id) = 1
               and r.is_enable = 1
               and u.user_id = ru.user_id)
           and exists (select 1 from mf_ref_user_role where user_id = u.user_id and f_get_isleaf_role(role_id) = 1)
           and u.login_name is not null
           and u.dept_id ='{self._dept}'
'''
        logging.info(f'sql={sql}')
        try:
            with connect_oracle(sql) as data:
                return data
        except Exception as e:
            print(f"Error fetching users: {e}")
            return []

    # 只返回一个user的login_name,返回一个字符串文本

    def chose_user(self, log_name=None):
        all_use = self.all_user()
        if not all_use:
            logging.info(f'没有用户,请维护角色')
            return '没有用户,请维护角色'
        if log_name:
            # 使用生成器表达式查找匹配项，找不到时返回默认值
            return next((i[0] for i in all_use if i[0] == log_name), '输入的用户非该角色用户🚀')
        else:
            # 直接返回第一个用户的用户名
            return all_use[0][0]

    # 获取userid
    def user_id(self, log_name=None) -> str:
        user_name = self.chose_user(log_name)
        sql = f"select user_id from mf_user where login_name = '{user_name}'"
        with connect_oracle(sql) as data:
            return data[0][0]

    @staticmethod
    def user_name(log_name):
        sql = f"select user_name from mf_user where login_name = '{log_name}'"
        with connect_oracle(sql) as data:
            return data[0][0]

    # 返回部门ID对应的部门name
    def dept_name(self):
        # 显示部门id
        sql = f"SELECT station_name FROM mf_station where station_id = '{self._dept}'"
        with connect_oracle(sql) as data:
            return data[0][0]

    # 查看这个用户都什么角色
    @classmethod
    def user_role(cls, log_name):
        sql = f'''
                select r.role_name
                from mf_ref_user_role ru, mf_user u, mf_rbac_role r
                where u.user_id = ru.user_id
                and ru.role_id = r.role_id
                and u.login_name = '{log_name}'
                and r.role_name <>'非大机类角色'
                '''
        with connect_oracle(sql) as results:
            result = [i[0] for i in results]
            return result

    @classmethod
    @time_decorator
    def all_role_user(cls):
        sql = f'''
SELECT 
    t.dept_id,
    (
        SELECT rt.role_name
        FROM mf_ref_user_role rut
        JOIN mf_rbac_role rt ON rut.role_id = rt.role_id
        WHERE rut.user_id = t.user_id
          AND f_get_isleaf_role(rt.role_id) = 1
        GROUP BY rt.role_name
    ) AS role_name,
    t.login_name
FROM (
    SELECT 
        ru.user_id, 
        ut.login_name,
        ut.dept_id
    FROM mf_ref_user_role ru
    JOIN mf_rbac_role r ON ru.role_id = r.role_id
    JOIN mf_user ut ON ut.user_id = ru.user_id
    WHERE f_get_isleaf_role(ru.role_id) = 1
      AND ut.login_name IS NOT NULL
      AND ut.dept_id IN (
          SELECT station_id
          FROM mf_station
          START WITH station_id = '00000'
          CONNECT BY PARENT_STATION_ID = PRIOR station_id
      )
    GROUP BY ru.user_id, ut.login_name, ut.dept_id
    HAVING COUNT(DISTINCT ru.role_id) = 1
) t
                '''
        with connect_oracle(sql) as results:
            return results

    @classmethod
    def user_station(cls, log_name):
        sql = f'''
                select st.station_name from mf_user ur   
                LEFT JOIN mf_station st
                on st.station_id = ur.station_id
                where login_name = '{log_name}'
                '''
        with connect_oracle(sql) as results:
            result = results[0][0]
            return result

# user= User("040S",'分公司领导').user_role('张国彪')
# print(user)
# print(a.all_user())
# print(a.chose_user())



