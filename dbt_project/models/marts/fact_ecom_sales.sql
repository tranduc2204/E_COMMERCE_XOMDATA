select 
    row_id, 
    order_id,
    order_date,
    customer_id,
    segment,
    region_code,
    product_code,
    quantity,
    sales,
    discount,
    profit, 
    _dlt_load_id,
    _dlt_id
from {{ ref('stg_ecom_sales') }}  
