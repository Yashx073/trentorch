SELECT o.user_id, o.product, u.name
FROM users u
JOIN orders o 
WHERE u.id = o.user_id
