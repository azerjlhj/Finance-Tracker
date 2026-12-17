INSERT INTO categories (name, type)
VALUES ('salary', 'income'),
             ('freelance', 'income'),
             ('business', 'income'),
             ('investments', 'income'),
             ('gifts', 'income'),
             ('other', 'income')
ON CONFLICT (name, type)
DO NOTHING;

INSERT INTO categories (name, type)
VALUES ('housing', 'expense'),
             ('groceries', 'expense'),
             ('transportation', 'expense'),
             ('utilities', 'expense'),
             ('healthcare', 'expense'),
             ('education', 'expense'),
             ('entertainment', 'expense'),
             ('shopping', 'expense'),
             ('dining out', 'expense'),
             ('insurance', 'expense'),
             ('subscriptions', 'expense'),
             ('other', 'expense')
ON CONFLICT (name, type)
DO NOTHING;
