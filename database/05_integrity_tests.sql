BEGIN;

-- Test 1: Reject an invalid category type
DO $$
BEGIN
    INSERT INTO categories (name, type)
    VALUES ('invalid_type_test', 'invalid');

    RAISE EXCEPTION 'FAIL: Invalid category type was accepted';

EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'PASS: Invalid category type was rejected';
END;
$$;

-- Test 2: Reject a duplicate category (name, type)
DO $$
BEGIN
    INSERT INTO categories (name, type)
    VALUES ('salary', 'income');

    RAISE EXCEPTION 'FAIL: Duplicate category (name, type) was accepted';

EXCEPTION
    WHEN unique_violation THEN
        RAISE NOTICE 'PASS: Duplicate category (name, type) was rejected';
END;
$$;

-- Test 3: Reject an empty category name
DO $$
BEGIN
    INSERT INTO categories (name, type)
    VALUES ('', 'expense');

    RAISE EXCEPTION 'FAIL: Empty category name was accepted';

EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'PASS: Empty category name was rejected';
END;
$$;

-- Test 4: Reject a space-only category name
DO $$
BEGIN
    INSERT INTO categories (name, type)
    VALUES ('   ', 'expense');

    RAISE EXCEPTION 'FAIL: Space-only category name was accepted';

EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'PASS: Space-only category name was rejected';
END;
$$;

-- Test 5: Reject a negative transaction amount
DO $$
BEGIN
    INSERT INTO transactions (
        category_id,
        amount,
        transaction_date
    )
    VALUES (
        (SELECT category_id
        FROM categories
        WHERE name = 'groceries' AND type = 'expense'),
        -100.00,
        CURRENT_DATE
    );
    RAISE EXCEPTION 'FAIL: Negative transaction amount was accepted';
EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'PASS: Negative transaction amount was rejected';
END;
$$;

-- Test 6: Reject a zero transaction amount
DO $$
BEGIN
    INSERT INTO transactions (
        category_id,
        amount,
        transaction_date
    )
    VALUES (
        (SELECT category_id
        FROM categories
        WHERE name = 'groceries' AND type = 'expense'),
        0.00,
        CURRENT_DATE
    );
    RAISE EXCEPTION 'FAIL: Zero transaction amount was accepted';
EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'PASS: Zero transaction amount was rejected';
END;
$$;

-- Test 7: Reject a NaN transaction amount
DO $$
BEGIN
    INSERT INTO transactions (
        category_id,
        amount,
        transaction_date
    )
    VALUES (
        (SELECT category_id
        FROM categories
        WHERE name = 'groceries' AND type = 'expense'),
        'NaN',
        CURRENT_DATE
    );
    RAISE EXCEPTION 'FAIL: NaN transaction amount was accepted';
EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'PASS: NaN transaction amount was rejected';
END;
$$;

-- Test 8: Reject a nonexistent category reference
DO $$
BEGIN
    INSERT INTO transactions (
        category_id,
        amount,
        transaction_date
    )
    VALUES (
        -1,
        100.00,
        CURRENT_DATE
    );
    RAISE EXCEPTION 'FAIL: Nonexistent category reference was accepted';
EXCEPTION
    WHEN foreign_key_violation THEN
        RAISE NOTICE 'PASS: Nonexistent category reference  was rejected';
END;
$$;

-- Test 9: Reject deletion of a referenced category
DO $$
BEGIN
    DELETE FROM categories
    WHERE name = 'salary' AND type = 'income';
    RAISE EXCEPTION 'FAIL: Deletion of category reference was accepted';
EXCEPTION
    WHEN restrict_violation OR foreign_key_violation THEN
        RAISE NOTICE 'PASS: Deletion of category reference  was rejected';
END;
$$;

-- Test 10: Reject type change of a referenced category
DO $$
BEGIN
    UPDATE categories
    SET type = 'expense'
    WHERE name = 'salary' AND type = 'income';
    RAISE EXCEPTION 'FAIL: Type change of referenced category was accepted';
EXCEPTION
    WHEN raise_exception  THEN
        IF SQLERRM = 'Cannot change the type of a category with existing transactions' THEN
            RAISE NOTICE 'PASS: Type change of referenced category was rejected';
        ELSE
            RAISE;
        END IF;
END;
$$;

-- Test 11: Accept a valid category insertion
DO $$
BEGIN
    INSERT INTO categories (name, type)
    VALUES ('integrity_test_category', 'expense');

    RAISE NOTICE 'PASS: Valid category insertion was accepted';
END;
$$;

-- Test 12: Accept a valid transaction insertion
DO $$
BEGIN
    INSERT INTO transactions (
        category_id,
        amount,
        transaction_date
    )
    VALUES (
        (SELECT category_id
        FROM categories
        WHERE name = 'integrity_test_category'
        AND type = 'expense'),
        100.00,
        CURRENT_DATE
    );

    RAISE NOTICE 'PASS: Valid transaction insertion was accepted';

END;
$$;

-- Test 13: Accept type change of an unreferenced category
DO $$
BEGIN
    INSERT INTO categories (name, type)
    VALUES ('integrity_test_unreferenced', 'expense');

    UPDATE categories
    SET type = 'income'
    WHERE name = 'integrity_test_unreferenced'
        AND type = 'expense';
    
    IF NOT FOUND THEN
        RAISE EXCEPTION 'FAIL: No category was updated';
    END IF;

    RAISE NOTICE 'PASS: Type change of unreferenced category was accepted';
END;
$$;


ROLLBACK;
