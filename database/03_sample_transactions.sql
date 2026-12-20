-- ==========================================
-- Finance Tracker
-- 03_sample_transactions.sql
-- Development data only
-- Execute only once
-- ==========================================

INSERT INTO transactions (
    category_id,
    amount,
    description,
    transaction_date
)
VALUES
    ((SELECT category_id FROM categories WHERE name = 'housing' AND type = 'expense'),
    600.00, 'Monthly rent', '2026-12-01'),

    ((SELECT category_id FROM categories WHERE name = 'groceries' AND type = 'expense'),
    85.50, 'Grocery shopping', '2026-12-02'),

    ((SELECT category_id FROM categories WHERE name = 'salary' AND type = 'income'),
    1500.00, 'Biweekly paycheck', '2026-12-04'),

    ((SELECT category_id FROM categories WHERE name = 'transportation' AND type = 'expense'),
    45.00, 'Fuel', '2026-12-05'),

    ((SELECT category_id FROM categories WHERE name = 'subscriptions' AND type = 'expense'),
    15.99, 'Monthly subscription', '2026-12-06'),

    ((SELECT category_id FROM categories WHERE name = 'freelance' AND type = 'income'),
    250.00, 'Freelance project', '2026-12-08'),

    ((SELECT category_id FROM categories WHERE name = 'utilities' AND type = 'expense'),
    95.00, 'Electricity bill', '2026-12-10'),

    ((SELECT category_id FROM categories WHERE name = 'dining out' AND type = 'expense'),
    32.75, 'Restaurant', '2026-12-12'),

    ((SELECT category_id FROM categories WHERE name = 'shopping' AND type = 'expense'),
    120.00, 'Clothing', '2026-12-15'),

    ((SELECT category_id FROM categories WHERE name = 'salary' AND type = 'income'),
    1500.00, 'Biweekly paycheck', '2026-12-18');