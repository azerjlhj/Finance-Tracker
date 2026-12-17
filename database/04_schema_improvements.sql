-- Prevent empty and space-only category names
ALTER TABLE categories
ADD CONSTRAINT chk_category_name_not_blank
CHECK (TRIM(name) <> '');

-- Prevent NaN transaction amounts
ALTER TABLE transactions
ADD CONSTRAINT chk_transaction_amount_not_nan
CHECK (amount <> 'NaN'::NUMERIC);