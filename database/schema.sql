-- database/schema.sql
-- PostgreSQL relational schemas structure for VisionAttend based on provided specifications

-- 1. admins
CREATE TABLE IF NOT EXISTS admins (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    password_hash TEXT NOT NULL,
    role VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. students
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    student_name VARCHAR(150) NOT NULL,
    college_id VARCHAR(30) UNIQUE NOT NULL,
    phone_number VARCHAR(15),
    email VARCHAR(150),
    branch VARCHAR(50),
    year INTEGER,
    section VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. student_faces
CREATE TABLE IF NOT EXISTS student_faces (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id) ON DELETE CASCADE,
    image_path TEXT NOT NULL,
    embedding_path TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. attendance
CREATE TABLE IF NOT EXISTS attendance (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id) ON DELETE CASCADE,
    attendance_date DATE NOT NULL,
    entry_time TIMESTAMP NOT NULL,
    exit_time TIMESTAMP,
    status VARCHAR(20) NOT NULL
);

-- 5. unknown_visitors
CREATE TABLE IF NOT EXISTS unknown_visitors (
    id SERIAL PRIMARY KEY,
    image_path TEXT NOT NULL,
    detected_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    camera_name VARCHAR(100) NOT NULL
);

-- 6. activity_logs
CREATE TABLE IF NOT EXISTS activity_logs (
    id SERIAL PRIMARY KEY,
    activity TEXT NOT NULL,
    performed_by VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 7. settings
CREATE TABLE IF NOT EXISTS settings (
    id SERIAL PRIMARY KEY,
    key VARCHAR(100) NOT NULL,
    value TEXT NOT NULL
);
