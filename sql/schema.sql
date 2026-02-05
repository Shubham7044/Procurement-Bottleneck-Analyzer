CREATE TABLE IF NOT EXISTS procurement_events (
    request_id TEXT,
    step TEXT,
    supplier TEXT,
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    status TEXT
);
