CREATE SCHEMA IF NOT EXISTS retail;

CREATE TABLE IF NOT EXISTS retail.regions (
    region_id SERIAL PRIMARY KEY,
    region_name TEXT NOT NULL,
    country TEXT NOT NULL,
    UNIQUE (region_name, country)
);

CREATE TABLE IF NOT EXISTS retail.stores (
    store_id SERIAL PRIMARY KEY,
    store_code TEXT NOT NULL UNIQUE,
    store_name TEXT NOT NULL,
    store_city TEXT NOT NULL,
    store_state TEXT NOT NULL,
    region_id INTEGER NOT NULL REFERENCES retail.regions(region_id)
);

CREATE TABLE IF NOT EXISTS retail.customers (
    customer_id SERIAL PRIMARY KEY,
    customer_code TEXT NOT NULL UNIQUE,
    customer_name TEXT NOT NULL,
    customer_email TEXT,
    customer_city TEXT,
    customer_state TEXT,
    signup_date DATE
);

CREATE TABLE IF NOT EXISTS retail.products (
    product_id SERIAL PRIMARY KEY,
    product_code TEXT NOT NULL UNIQUE,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    sub_category TEXT,
    list_price NUMERIC(12,2) NOT NULL DEFAULT 0,
    unit_cost NUMERIC(12,2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS retail.calendar (
    date_id DATE PRIMARY KEY,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    quarter INTEGER NOT NULL,
    day_of_week TEXT NOT NULL,
    is_weekend BOOLEAN NOT NULL
);

CREATE TABLE IF NOT EXISTS retail.sales (
    sale_id BIGSERIAL PRIMARY KEY,
    order_id TEXT NOT NULL,
    line_number INTEGER NOT NULL,
    order_datetime TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    customer_id INTEGER REFERENCES retail.customers(customer_id),
    product_id INTEGER NOT NULL REFERENCES retail.products(product_id),
    store_id INTEGER NOT NULL REFERENCES retail.stores(store_id),
    date_id DATE NOT NULL REFERENCES retail.calendar(date_id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
    unit_cost NUMERIC(12,2) NOT NULL CHECK (unit_cost >= 0),
    discount NUMERIC(5,2) NOT NULL CHECK (discount >= 0 AND discount <= 100),
    gross_revenue NUMERIC(14,2) NOT NULL,
    discount_amount NUMERIC(14,2) NOT NULL,
    net_revenue NUMERIC(14,2) NOT NULL,
    cost_amount NUMERIC(14,2) NOT NULL,
    profit_amount NUMERIC(14,2) NOT NULL,
    profit_margin_pct NUMERIC(6,2) NOT NULL,
    sales_channel TEXT DEFAULT 'POS',
    notes TEXT,
    UNIQUE(order_id, line_number, product_id)
);

CREATE INDEX IF NOT EXISTS ix_sales_order_datetime ON retail.sales(order_datetime);
CREATE INDEX IF NOT EXISTS ix_sales_store_id ON retail.sales(store_id);
CREATE INDEX IF NOT EXISTS ix_sales_customer_id ON retail.sales(customer_id);
CREATE INDEX IF NOT EXISTS ix_sales_product_id ON retail.sales(product_id);
CREATE INDEX IF NOT EXISTS ix_sales_date_id ON retail.sales(date_id);

CREATE OR REPLACE VIEW retail.v_sales_summary AS
SELECT
    s.order_id,
    s.line_number,
    s.order_datetime,
    c.customer_code,
    c.customer_name,
    p.product_code,
    p.product_name,
    p.category,
    st.store_code,
    st.store_name,
    st.store_city,
    st.store_state,
    r.region_name,
    ca.year,
    ca.month,
    s.quantity,
    s.unit_price,
    s.unit_cost,
    s.discount,
    s.gross_revenue,
    s.discount_amount,
    s.net_revenue,
    s.cost_amount,
    s.profit_amount,
    s.profit_margin_pct
FROM retail.sales s
JOIN retail.customers c ON c.customer_id = s.customer_id
JOIN retail.products p ON p.product_id = s.product_id
JOIN retail.stores st ON st.store_id = s.store_id
JOIN retail.regions r ON r.region_id = st.region_id
JOIN retail.calendar ca ON ca.date_id = s.date_id;

