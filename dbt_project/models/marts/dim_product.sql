select 
    product_code,
    product                     as product_name,
    category                    as category_product,
    subcategory                 as subcategory_product,
    _dlt_load_id,
    _dlt_id
from {{ ref('stg_product')}}