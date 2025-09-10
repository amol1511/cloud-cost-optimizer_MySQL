CREATE TABLE IF NOT EXISTS cloud_costs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    provider VARCHAR(50),
    service VARCHAR(100),
    resource_id VARCHAR(100),
    region VARCHAR(50),
    month DATE,
    cost_usd DECIMAL(10,2),
    cpu_avg FLOAT,
    hours_running INT,
    tags JSON
);

CREATE TABLE IF NOT EXISTS ai_recommendations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    resource_id VARCHAR(100),
    summary TEXT,
    advantage TEXT,
    disadvantage TEXT,
    ai_generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO cloud_costs (provider, service, resource_id, region, month, cost_usd, cpu_avg, hours_running, tags)
VALUES 
('AWS','EC2','i-abc123','us-east-1','2025-09-01', 120.50, 15, 600, '{{"env":"prod"}}'),
('GCP','Compute Engine','vm-123','us-central1','2025-09-01', 80.20, 35, 720, '{{"env":"dev"}}');
