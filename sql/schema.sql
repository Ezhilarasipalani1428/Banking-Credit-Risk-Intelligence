-- Banking Credit Risk Intelligence System
-- Database schema export
SET FOREIGN_KEY_CHECKS = 0;

CREATE TABLE `accounts` (
  `account_id` text,
  `customer_id` text,
  `account_type` text,
  `account_balance` int DEFAULT NULL,
  `account_status` text,
  `account_open_year` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `customer_outcomes` (
  `customer_id` text,
  `total_transactions` double DEFAULT NULL,
  `active_accounts` double DEFAULT NULL,
  `churn_flag` int DEFAULT NULL,
  `has_account` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `customers` (
  `customer_id` text,
  `age` int DEFAULT NULL,
  `gender` text,
  `region` text,
  `employment_type` text,
  `monthly_income` int DEFAULT NULL,
  `credit_score` int DEFAULT NULL,
  `customer_since_year` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `loan_outcomes` (
  `loan_id` text,
  `customer_id` text,
  `loan_amount` int DEFAULT NULL,
  `interest_rate` double DEFAULT NULL,
  `credit_score` int DEFAULT NULL,
  `monthly_income` int DEFAULT NULL,
  `avg_days_past_due` double DEFAULT NULL,
  `missed_payment_rate` double DEFAULT NULL,
  `default_flag` int DEFAULT NULL,
  `has_repayment_history` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `loans` (
  `loan_id` text,
  `customer_id` text,
  `loan_type` text,
  `loan_amount` int DEFAULT NULL,
  `interest_rate` double DEFAULT NULL,
  `loan_tenure_months` int DEFAULT NULL,
  `loan_start_year` int DEFAULT NULL,
  `loan_status` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `repayments` (
  `repayment_id` text,
  `loan_id` text,
  `due_amount` int DEFAULT NULL,
  `days_past_due` int DEFAULT NULL,
  `payment_status` text,
  `paid_amount` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `transactions` (
  `transaction_id` text,
  `account_id` text,
  `transaction_type` text,
  `transaction_amount` double DEFAULT NULL,
  `transaction_channel` text,
  `transaction_month` int DEFAULT NULL,
  `transaction_year` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

SET FOREIGN_KEY_CHECKS = 1;