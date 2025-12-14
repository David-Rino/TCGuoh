-- Temp SQL File to Outline Database Tables

-- Base TCGPlayer Formatting

CREATE TABLE Categories (
    categories_id INT PRIMARY KEY,
    category_name TEXT
);

CREATE TABLE Sets (
    set_id INT PRIMARY KEY, 
    categories_id INT NOT NULL REFERENCES Categories(categories_id),
    set_name TEXT,
    set_code TEXT,
    release_date DATE
);

CREATE TABLE Products (
    product_id INT PRIMARY KEY,
    set_id INT REFERENCES Sets(set_id),
    product_name TEXT,
    clean_name TEXT,
    image_url TEXT,
    url TEXT,
    image_count INT,
    subtype_name TEXT,
    product_type TEXT,
    modified_on DATE
);

CREATE TABLE OnePieceCard (
    onepiececard_id INT PRIMARY KEY,
    rarity TEXT,
    card_number TEXT,
    description TEXT,
    color TEXT,
    card_type TEXT,
    cost INT,
    power INT,
    counter INT,
    attribute TEXT,
    life INT
);

CREATE TABLE OnePieceCardListing (
    onepiececardlisting_id INT PRIMARY KEY,
    onepiececard_id INT NOT NULL REFERENCES OnePieceCard(onepiececard_id),
    product_id INT NOT NULL REFERENCES Products(product_id),
    low_price INT,
    mid_price INT,
    high_price INT,
    market_price INT
);
