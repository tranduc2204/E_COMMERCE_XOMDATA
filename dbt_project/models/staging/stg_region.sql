select 
    region_code,
    city,
    state,
    country,
    country_latitude,
    country_longitude,
    region,
    market,
    _dlt_load_id,
    _dlt_id
from {{ source('e_commerce', 'region') }}
