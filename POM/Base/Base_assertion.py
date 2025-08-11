import logging
from commons.utils import connect_oracle, format_output, connect_oracle_parameterization, connect_oracle_new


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

    def assertion_count(self):
        pass

    # @staticmethod
    # # 用于查询重置条件断言（需要将所有的结果合并为一个列表）
    # # 查询count(*)
    # 改为assertion_counts
    # def query_assertion_counts(sql_file, sql_add, is_sql_path=True):
    #     if is_sql_path:
    #         with open(sql_file, encoding='utf-8') as text:
    #             base_sql = text.read()
    #     else:
    #         base_sql = sql_file
    #     expected_results = []
    #     for j in sql_add:
    #         sql = f"{base_sql} {j}"
    #         logging.info(f'组合后的sql:{sql}')
    #         with connect_oracle(sql) as results:
    #             expected_results.append(results[0][0])
    #     return expected_results


    # @staticmethod
    # # 用于查询重置条件断言（需要将所有的结果合并为一个列表）
    # def assertion(sql_file):
    #     with open(sql_file, encoding='utf-8') as text:
    #         sql = text.read()
    #     with connect_oracle(sql=sql) as conn:
    #         processed_data = [list('' if x is None else x for x in item) for item in conn]
    #         return processed_data
