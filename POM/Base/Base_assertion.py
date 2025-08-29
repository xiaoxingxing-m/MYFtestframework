import logging

from POM.project.BaseAsset import Asset
from commons.utils import connect_oracle, format_output, connect_oracle_new


class Assertion:

    @staticmethod
    # 用于查询重置条件断言（需要将所有的结果合并为一个列表）
    # 以前的方法，后期不用
    def query_assertion(sql_file, **case):
        with open(sql_file, encoding='utf-8') as text:
            base_sql = text.read()
        expected_results = []
        for i, j in case.items():
            sql = f"{base_sql} {j}"
            logging.info(f'组合后的sql:{sql}')
            # print(sql)
            with connect_oracle(sql) as results:
                result = [[format_output(c) for c in list(row)] for row in results]
                expected_results.append(result)
        return expected_results

    @staticmethod
    def assertion_counts(sql_file, sql_add, parameterization=None, is_sql_path=True):
        if is_sql_path:
            with open(sql_file, encoding='utf-8') as text:
                base_sql = text.read()
        else:
            base_sql = sql_file
        expected_results = []
        for j in sql_add:
            sql = f"{base_sql} {j}"
            logging.info(f'组合后的sql:{sql}')
            with connect_oracle_new(sql, parameterization) as results:
                expected_results.append(results[0][0])
        return expected_results

    @staticmethod
    def assertion_count(sql_file, parameterization=None, is_sql_path=True):
        if is_sql_path:
            with open(sql_file, encoding='utf-8') as text:
                base_sql = text.read()
        else:
            base_sql = sql_file

        with connect_oracle_new(base_sql, parameterization) as results:
            # print( results)
            result = results[0][0]
        return result

    @staticmethod
    def assertion_lists(sql_file, sql_add, parameterization=None, is_sql_path=True):
        if is_sql_path:
            with open(sql_file, encoding='utf-8') as text:
                base_sql = text.read()
        else:
            base_sql = sql_file
        for j in sql_add:
            sql = f"{base_sql} {j}"
            logging.info(f'组合后的sql:{sql}')
            # print(f'组合后的sql:{sql}')
            with connect_oracle_new(sql, parameterization) as results:
                result = [[format_output(c) for c in list(row)] for row in results]
        return result

    @staticmethod
    # [
    # ['XR202405305746', '小修', '白洪然, 王东博, 赵昌强, 王国鑫, 熊苏楠, 鲁鑫宇', '', '陕西分公司', '', '', ''],
    # ['LX2024032715629389', '生产内临修', '白洪然, 王东博, 赵昌强, 王国鑫, 熊苏楠, 鲁鑫宇', '', '陕西分公司', '', '', '']
    # ]
    # 用于列表页数据核对用
    def assertion_list(sql_file, parameterization=None, is_sql_path=True):
        if is_sql_path:
            with open(sql_file, encoding='utf-8') as text:
                sql = text.read()
                with connect_oracle_new(sql, parameterization) as results:
                    processed_data = [list('' if x is None else x for x in item) for item in results]
                return processed_data
        else:
            with connect_oracle_new(sql=sql_file, parameterization=parameterization) as results:
                processed_data = [list('' if x is None else x for x in item) for item in results]
            return processed_data

# sql_file = r'..\..\assertion_sql\设备台账\作业记录-维修记录数据权限3sql'
# parameterization = {'asset_id': 'FF159C1835ED401584A2D900FDD4D6CE'}
# expected_results = Assertion.assertion_list(sql_file, parameterization=parameterization)
# print(expected_results) w.asset_id = :asset_id  FF159C1835ED401584A2D900FDD4D6CE

# sql  ="select count(*) from wo_workorder w where w.asset_id = :asset_id and w.istask = 0 and w.worktype = '润滑保养' order by w.dormer_num desc "
# parameterization= {'asset_id': 'FF159C1835ED401584A2D900FDD4D6CE'}
# re = Assertion.assertion_count(sql, parameterization=parameterization, is_sql_path=False)
# print(re)
# case =[['015990002CZ'],['791020002CZ'],['018050001CZ']]
# sql  ="select count(*) from wo_workorder w where w.asset_id =:asset_id and w.istask = 0 and w.worktype = '润滑保养' order by w.dormer_num desc "
#
# a = Asset('015990002CZ')
# u_id = a.get_asset_info()['Uid']
# print('资产id', u_id)
# parameterization= {'asset_id': u_id}
# a = {'asset_id':'FF159C1835ED401584A2D900FDD4D6CE'}
# re=Assertion.assertion_count(sql, parameterization=a, is_sql_path=False)
# print('数据库查询出来的结果：',re)