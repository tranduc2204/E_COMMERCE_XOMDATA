select 
    product_code,
    product,
    category,
    subcategory,
    _dlt_load_id,
    _dlt_id
from {{ source('e_commerce', 'product') }}  

