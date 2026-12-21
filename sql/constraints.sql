-- Banking Credit Risk Intelligence System
-- Primary keys and foreign key constraints

ALTER TABLE customers
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (customer_id);

ALTER TABLE accounts
       MODIFY account_id VARCHAR(20) NOT NULL,
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (account_id),
       ADD CONSTRAINT fk_accounts_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id);

ALTER TABLE loans
       MODIFY loan_id VARCHAR(20) NOT NULL,
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (loan_id),
       ADD CONSTRAINT fk_loans_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id);

ALTER TABLE customer_outcomes
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (customer_id),
       ADD CONSTRAINT fk_customer_outcomes_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id);

ALTER TABLE loan_outcomes
       MODIFY loan_id VARCHAR(20) NOT NULL,
       MODIFY customer_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (loan_id),
       ADD CONSTRAINT fk_loan_outcomes_loan
       FOREIGN KEY (loan_id) REFERENCES loans(loan_id),
       ADD CONSTRAINT fk_loan_outcomes_customer
       FOREIGN KEY (customer_id) REFERENCES customers(customer_id);

ALTER TABLE repayments
       MODIFY repayment_id VARCHAR(20) NOT NULL,
       MODIFY loan_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (repayment_id),
       ADD CONSTRAINT fk_repayments_loan
       FOREIGN KEY (loan_id) REFERENCES loans(loan_id);

ALTER TABLE transactions
       MODIFY transaction_id VARCHAR(20) NOT NULL,
       MODIFY account_id VARCHAR(20) NOT NULL,
       ADD PRIMARY KEY (transaction_id),
       ADD CONSTRAINT fk_transactions_account
       FOREIGN KEY (account_id) REFERENCES accounts(account_id);

