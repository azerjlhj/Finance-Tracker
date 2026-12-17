CREATE TABLE categories (
    category_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    type VARCHAR(10) NOT NULL CHECK (type = 'income' OR type = 'expense'),
    UNIQUE (name, type)
);

CREATE TABLE transactions (
    transaction_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    category_id INTEGER NOT NULL,    
    amount NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
    description VARCHAR(255),
    transaction_date DATE NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
        ON DELETE RESTRICT
);

CREATE FUNCTION prevent_category_type_change() 
RETURNS TRIGGER 
LANGUAGE plpgsql 
AS $$ 
BEGIN
    IF OLD.type <> NEW.type AND EXISTS(
        SELECT 1
        FROM transactions
        WHERE category_id = OLD.category_id
    ) THEN
        RAISE EXCEPTION
            'Cannot change the type of a category with existing transactions';
    END IF;
    RETURN NEW;
END;
$$;

CREATE TRIGGER trg_prevent_category_type_change
BEFORE UPDATE ON categories
FOR EACH ROW
EXECUTE FUNCTION prevent_category_type_change();

CREATE INDEX idx_transactions_transaction_date
ON transactions (transaction_date);

CREATE INDEX idx_transactions_category_id
ON transactions (category_id);