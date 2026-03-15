-- College Enquiry Chatbot Database Schema
-- MySQL Database

CREATE DATABASE IF NOT EXISTS college_chatbot;
USE college_chatbot;

-- User Table
CREATE TABLE IF NOT EXISTS users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Query Table
CREATE TABLE IF NOT EXISTS queries (
    query_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    question TEXT NOT NULL,
    asked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL
);

-- FAQ Table
CREATE TABLE IF NOT EXISTS faqs (
    faq_id INT PRIMARY KEY AUTO_INCREMENT,
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    keywords TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Response Table
CREATE TABLE IF NOT EXISTS responses (
    response_id INT PRIMARY KEY AUTO_INCREMENT,
    query_id INT NOT NULL,
    faq_id INT,
    answer TEXT NOT NULL,
    confidence_score DECIMAL(5,2),
    responded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (query_id) REFERENCES queries(query_id) ON DELETE CASCADE,
    FOREIGN KEY (faq_id) REFERENCES faqs(faq_id) ON DELETE SET NULL
);

-- Chat History Table
CREATE TABLE IF NOT EXISTS chat_history (
    history_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    message TEXT NOT NULL,
    is_user_message BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Admin Table
CREATE TABLE IF NOT EXISTS admins (
    admin_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert Sample FAQs
INSERT INTO faqs (question, answer, keywords) VALUES
('What courses are available?', 
 'We offer various undergraduate and postgraduate programs including Computer Science, Information Technology, Electronics, Mechanical Engineering, Civil Engineering, Business Administration, and Commerce. Each program is designed to provide industry-relevant skills.',
 'course,courses,program,programs,degree,available,offer,study'),

('What is the admission process?',
 'The admission process involves: 1) Fill out the online application form on our website, 2) Submit required documents (10th & 12th mark sheets, ID proof), 3) Appear for entrance test (if applicable), 4) Attend counseling session, 5) Pay admission fees. The entire process takes 2-3 weeks.',
 'admission,apply,application,enroll,enrollment,join,process,procedure,steps'),

('What are the fees?',
 'Fee structure varies by program: Engineering courses: ₹80,000-₹1,20,000 per year, Management courses: ₹60,000-₹90,000 per year, Commerce courses: ₹40,000-₹60,000 per year. Scholarship opportunities are available for meritorious students.',
 'fee,fees,cost,price,tuition,payment,charges,expensive,scholarship'),

('Tell me about campus facilities',
 'Our campus includes modern computer labs with latest software, well-equipped library with 50,000+ books, sports complex with indoor and outdoor facilities, hostel accommodation for boys and girls, cafeteria serving hygienic food, Wi-Fi enabled campus, and seminar halls with audio-visual equipment.',
 'facility,facilities,campus,infrastructure,lab,library,hostel,sports,cafeteria,wifi'),

('What is the placement record?',
 'Our college has a strong placement record with 85% students placed in top companies. Average package is ₹4.5 LPA, highest package reaches ₹12 LPA. We have tie-ups with companies like TCS, Infosys, Wipro, Cognizant, and many startups. Regular training and internship opportunities are provided.',
 'placement,placements,job,jobs,recruit,recruitment,company,companies,package,salary,career'),

('Is there a hostel facility?',
 'Yes, we provide separate hostel facilities for boys and girls with 24/7 security, mess facility serving nutritious meals, Wi-Fi connectivity, recreation rooms, and study areas. Hostel fees range from ₹40,000-₹60,000 per year including accommodation and meals.',
 'hostel,accommodation,stay,residence,room,mess,boarding,living'),

('What are the eligibility criteria?',
 'Eligibility varies by program: For Engineering - 10+2 with Physics, Chemistry, Maths (minimum 50% marks), For Management - Graduation in any discipline (minimum 50% marks), For Commerce - 10+2 in Commerce stream (minimum 45% marks). Entrance test scores may be required.',
 'eligibility,eligible,criteria,requirement,requirements,qualify,qualification,marks,percentage'),

('When does the academic session start?',
 'The academic session typically starts in August for undergraduate programs and July-August for postgraduate programs. Admissions usually open in April-May. Please check our website for exact dates and deadlines.',
 'session,start,begin,when,date,academic year,semester,classes');

-- Create indexes for better performance
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_query_user ON queries(user_id);
CREATE INDEX idx_response_query ON responses(query_id);
CREATE INDEX idx_chat_user ON chat_history(user_id);
CREATE INDEX idx_faq_keywords ON faqs(keywords(100));
