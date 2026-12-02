select id,visit_date,people from(
    select *,lead(id,1) over(order by id)as next1,
    lag(id,1) over(order by id)as prev1,
    lead(id,2) over(order by id)as next2,
    lag(id,2) over(order by id)as prev2
    from stadium where people>=100
)as t
where (next1=id+1 and next2=id+2)
or (prev1=id-1 and next1=id+1)
or(prev1=id-1 and prev2=id-2)
order by visit_date