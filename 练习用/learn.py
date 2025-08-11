from commons.utils import connect_oracle_parameterization
sql = "select count(*) from wo_ptool t where exists (select 1 from wo_workorder where istask =:istask and wo_num = t.wo_num and asset_id= :asset_id )"
parameterization = {'istask':'0','asset_id':"FF159C1835ED401584A2D900FDD4D6CE"}

# print(next(connect_oracle_parameterization(sql, parameterization)))
