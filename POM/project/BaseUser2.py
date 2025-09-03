# 创建一个User类，用来管理登录系统的用户
import json
import logging

from commons.decorator import time_decorator
from commons.utils import connect_oracle, connect_oracle_new, load_json


class User:

    # 只返回一个user的login_name,返回一个字符串文本

    # def chose_user(self, log_name=None):
    #     all_use = self.all_user()
    #     if not all_use:
    #         logging.info(f'没有用户,请维护角色')
    #         return '没有用户,请维护角色'
    #     if log_name:
    #         # 使用生成器表达式查找匹配项，找不到时返回默认值
    #         return next((i[0] for i in all_use if i[0] == log_name), '输入的用户非该角色用户🚀')
    #     else:
    #         # 直接返回第一个用户的用户名
    #         return all_use[0][0]

    @staticmethod
    @time_decorator
    def all_role_user():
        sql_file = r'D:\pycharm\MYFtestframework\assertion_sql\基础sql\所有角色人员sql.txt'
        with open(sql_file, encoding='utf-8') as text:
            sql = text.read()
        with connect_oracle_new(sql) as results:
            c = results
        users_list = []
        for i in c:
            # 创建一个新的字典
            user_dict = {'单位ID': i[0], 'user_id': i[1], '用户名': i[2], '角色': i[3], '登录名': i[4]}
            users_list.append(user_dict)
        # 将整个列表写入 JSON 文件
        file_path = r'D:\pycharm\MYFtestframework\JSON\USER_JSON\user_json1.json'
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(users_list, file, ensure_ascii=False, indent=4)
            print(r"人员初始化完毕，用户数据已保存为 JSON 文件：{file_path}")

    @staticmethod
    # 获取用户的单位名,单位ID，部门名，部门ID
    def user_station(log_name):
        sql = f'''
                select
                st.station_name,
                st.station_id,
                ur. dept_id,
                st2.station_name
                from mf_user ur
                LEFT JOIN mf_station st
                on st.station_id = ur.station_id
                LEFT JOIN mf_station st2
                on st2.station_id = ur.dept_id
                where login_name =:log_name
                '''
        par = {'log_name': log_name}
        with connect_oracle_new(sql, parameterization=par) as results:
            results1 = results
            if not results:
                return '您输入的用户不存在'
            else:
                result = {'单位': results1[0][0], '单位ID': results1[0][1], '部门': results1[0][2],
                          '部门ID': results1[0][3]}
                return result

    # 查看这个用户都什么角色
    @staticmethod
    def user_role(log_name):
        sql = f'''
                select r.role_name
                from mf_ref_user_role ru, mf_user u, mf_rbac_role r
                where u.user_id = ru.user_id
                and ru.role_id = r.role_id
                and u.login_name =:log_name
                and r.role_name <>'非大机类角色'
                '''
        par = {'log_name': log_name}
        with connect_oracle_new(sql, parameterization=par) as results:
            results1 = results
            if not results:
                return '您输入的用户不存在'
            else:
                # results1 = {'单位':results1[0][0],'单位ID':results1[0][1],'部门':results1[0][2],'部门ID':results1[0][3]}
                role_names = [role[0] for role in results1]
                # result = ",".join(role_names)
                return role_names

    @staticmethod
    @time_decorator
    # 在用户json文件中根据部门ID和角色，查找用户，结果只返回一个登录名
    def find_user(dept_id, role, log_name=None):
        data = load_json(r'D:\pycharm\MYFtestframework\JSON\USER_JSON\user_json1.json')
        if log_name:
            for user in data:
                if user['单位ID'] == dept_id and user['角色'] == role and user['登录名'] == log_name:
                    return user['登录名']
        else:
            # Looking for any user matching criteria
            matching_users = [
                user['登录名'] for user in data
                if user['单位ID'] == dept_id and user['角色'] == role
            ]
            if matching_users:
                return matching_users[0]
        raise ValueError("未找到匹配的用户")


# user= User("040S",'分公司领导').user_role('张国彪')
# print(user)
# print(User.all_role_user())
# print(User.user_station('zhangwei'))
# print(User.user_role('梁建桐'))
# print(User.find_user('0402001', '操作工', '苏金龙'))
