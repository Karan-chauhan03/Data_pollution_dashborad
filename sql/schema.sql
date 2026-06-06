-- Schema for Pollution Analytics

DROP TABLE IF EXISTS pollution;

CREATE TABLE pollution (
    id SERIAL PRIMARY KEY,
    state VARCHAR(255),
    city VARCHAR(255),
    station VARCHAR(255),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    last_update TIMESTAMP,
    co DECIMAL(10, 2),
    nh3 DECIMAL(10, 2),
    no2 DECIMAL(10, 2),
    ozone DECIMAL(10, 2),
    pm10 DECIMAL(10, 2),
    pm25 DECIMAL(10, 2),
    so2 DECIMAL(10, 2),
    risk_score DECIMAL(10, 2)
);
