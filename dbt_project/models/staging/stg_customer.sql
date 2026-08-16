<<<<<<< HEAD
select *
from {{ ref('stg_customer') }}  
=======


select 
    customer_id,
    first_name,
    last_name,
    birth_date,
    marital_status,
    gender,
    email_address,
    annual_income,
    education_level,
    occupation,
    home_owner,
    _dlt_load_id,
    _dlt_id
from {{ source('e_commerce', 'customer') }}  

>>>>>>> 7967313 (update)
