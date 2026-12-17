-- Run in a selected Google Cloud project. Dataset must already exist.
CREATE TABLE IF NOT EXISTS `portfolio.orders` (
  order_id STRING NOT NULL,
  order_date DATE NOT NULL,
  region STRING NOT NULL,
  amount_cents INT64 NOT NULL
)
PARTITION BY order_date
CLUSTER BY region;
