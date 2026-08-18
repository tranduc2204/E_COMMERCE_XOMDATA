-- Hey, the CEO asked a quick one: what's the total all-time  , 
-- and what's the total profittotal profit? I need the 2 numbers to answer the CEO in 10 minutes.

-- — Head of Finance

{{ config(materialized='view') }}


select 
 		CAST(SUM(sales) AS DECIMAL(16, 2)) astotal_sales,
		CAST (sum (profit) as DECIMAL(16,2)) AS total_profit
from sqlserver_data.ecom_sales es 





















