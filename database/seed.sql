INSERT INTO retail.regions (region_name, country)
VALUES
    ('North', 'Mexico'),
    ('Central', 'Mexico'),
    ('South', 'Mexico')
ON CONFLICT (region_name, country) DO NOTHING;
