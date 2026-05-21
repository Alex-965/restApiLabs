CREATE TABLE IF NOT EXISTS books (
    id VARCHAR(36) PRIMARY KEY, 
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'available',
    year INT
);

TRUNCATE TABLE books CASCADE;

INSERT INTO books (id, title, author, description, status, year) VALUES
('1', 'The Hobbit', 'J.R.R. Tolkien', 'A great fantasy adventure', 'available', 1937),
('2', '1984', 'George Orwell', 'Dystopian social science fiction novel', 'available', 1949),
('3', 'Fahrenheit 451', 'Ray Bradbury', 'Dystopian novel about a future American society', 'available', 1953),
('4', 'The Great Gatsby', 'F. Scott Fitzgerald', 'A story of values in the Golden Twenties', 'available', 1925);