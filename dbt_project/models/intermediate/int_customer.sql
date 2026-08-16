select 
    customer_id,
    first_name,
    last_name,
    birth_date,
    case when marital_status = 'S' then 'Single'
         when marital_status = 'M' then 'Married'
         else 'N/A' end as marital_status,
    case when gender = 'M' then 'Male'
         when gender = 'F' then 'Female'
         else 'N/A' end as gender,
    email_address,
    annual_income,
    education_level,
    occupation,
    case when home_owner = 'Y' then 'Yes'
         when home_owner = 'N' then 'No'
         else 'N/A' end as home_owner,
    _dlt_load_id,
    _dlt_id
from {{ ref('stg_customer') }} 
