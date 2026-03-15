from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error
import re
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Change this to your MySQL username
    'password': '',  # Change this to your MySQL password
    'database': 'college_chatbot'
}

# Simple NLP Processing Class
class SimpleNLP:
    def __init__(self):
        self.stop_words = {'the', 'is', 'are', 'was', 'were', 'a', 'an', 'and', 'or', 
                          'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
    
    def normalize_text(self, text):
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def tokenize(self, text):
        text = self.normalize_text(text)
        words = text.split()
        words = [w for w in words if w not in self.stop_words and len(w) > 2]
        return words
    
    def calculate_similarity(self, query, faq):
        query_tokens = self.tokenize(query)
        query_normalized = self.normalize_text(query)
        
        score = 0
        keywords = faq['keywords'].split(',') if isinstance(faq['keywords'], str) else faq['keywords']
        
        for keyword in keywords:
            keyword = keyword.strip()
            keyword_normalized = self.normalize_text(keyword)
            keyword_tokens = keyword_normalized.split()
            
            if len(keyword_tokens) > 1:
                if keyword_normalized in query_normalized:
                    score += 15
            
            for query_token in query_tokens:
                for keyword_token in keyword_tokens:
                    if query_token == keyword_token:
                        score += 8
                    elif keyword_token in query_token or query_token in keyword_token:
                        score += 3
        
        return score
    
    def find_best_match(self, query, faq_list):
        best_match = None
        highest_score = 0
        
        for faq in faq_list:
            score = self.calculate_similarity(query, faq)
            
            if score > highest_score:
                highest_score = score
                best_match = faq
        
        if highest_score >= 8:
            return best_match, highest_score
        
        return None, 0

# Initialize NLP processor
nlp = SimpleNLP()

# Database Helper Functions
def get_db_connection():
    """Create database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def get_all_faqs():
    """Retrieve all FAQs from database"""
    connection = get_db_connection()
    if not connection:
        return []
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM faqs ORDER BY faq_id")
        faqs = cursor.fetchall()
        return faqs
    except Error as e:
        print(f"Error fetching FAQs: {e}")
        return []
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def add_faq_to_db(question, answer, keywords):
    """Add new FAQ to database"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        keywords_str = ','.join(keywords) if isinstance(keywords, list) else keywords
        query = "INSERT INTO faqs (question, answer, keywords) VALUES (%s, %s, %s)"
        cursor.execute(query, (question, answer, keywords_str))
        connection.commit()
        return True
    except Error as e:
        print(f"Error adding FAQ: {e}")
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def delete_faq_from_db(faq_id):
    """Delete FAQ from database"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        query = "DELETE FROM faqs WHERE faq_id = %s"
        cursor.execute(query, (faq_id,))
        connection.commit()
        return True
    except Error as e:
        print(f"Error deleting FAQ: {e}")
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def save_query(user_id, question):
    """Save user query to database"""
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        cursor = connection.cursor()
        query = "INSERT INTO queries (user_id, question) VALUES (%s, %s)"
        cursor.execute(query, (user_id, question))
        connection.commit()
        return cursor.lastrowid
    except Error as e:
        print(f"Error saving query: {e}")
        return None
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def save_response(query_id, faq_id, answer, confidence):
    """Save bot response to database"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        query = "INSERT INTO responses (query_id, faq_id, answer, confidence_score) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (query_id, faq_id, answer, confidence))
        connection.commit()
        return True
    except Error as e:
        print(f"Error saving response: {e}")
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.json
    user_message = data.get('message', '')
    user_id = data.get('user_id', None)  # Optional user tracking
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    # Get FAQs from database
    faqs = get_all_faqs()
    
    # Save query to database
    query_id = save_query(user_id, user_message)
    
    # Find best matching FAQ
    match, score = nlp.find_best_match(user_message, faqs)
    
    if match:
        confidence = min(100, int((score / 30) * 100))
        response = {
            'answer': match['answer'],
            'confidence': confidence,
            'matched_question': match['question']
        }
        
        # Save response to database
        if query_id:
            save_response(query_id, match['faq_id'], match['answer'], confidence)
    else:
        response = {
            'answer': "I'm sorry, I couldn't find information about that. Could you please rephrase your question or try asking about:\n• Available courses\n• Admission process\n• Fee structure\n• Campus facilities\n• Placements\n• Hostel facilities",
            'confidence': 0,
            'matched_question': None
        }
        
        # Save default response
        if query_id:
            save_response(query_id, None, response['answer'], 0)
    
    return jsonify(response)

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    """Get all FAQs"""
    faqs = get_all_faqs()
    return jsonify(faqs)

@app.route('/api/faqs', methods=['POST'])
def add_faq():
    """Add new FAQ"""
    data = request.json
    
    question = data.get('question', '').strip()
    answer = data.get('answer', '').strip()
    keywords = data.get('keywords', [])
    
    if not question or not answer or not keywords:
        return jsonify({'error': 'Missing required fields'}), 400
    
    success = add_faq_to_db(question, answer, keywords)
    
    if success:
        return jsonify({'message': 'FAQ added successfully'}), 201
    else:
        return jsonify({'error': 'Failed to add FAQ'}), 500

@app.route('/api/faqs/<int:faq_id>', methods=['DELETE'])
def delete_faq(faq_id):
    """Delete FAQ"""
    success = delete_faq_from_db(faq_id)
    
    if success:
        return jsonify({'message': 'FAQ deleted successfully'})
    else:
        return jsonify({'error': 'Failed to delete FAQ'}), 500

@app.route('/api/faqs/<int:faq_id>', methods=['PUT'])
def update_faq(faq_id):
    """Update FAQ"""
    data = request.json
    connection = get_db_connection()
    
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor()
        question = data.get('question')
        answer = data.get('answer')
        keywords = data.get('keywords')
        
        keywords_str = ','.join(keywords) if isinstance(keywords, list) else keywords
        
        query = "UPDATE faqs SET question = %s, answer = %s, keywords = %s WHERE faq_id = %s"
        cursor.execute(query, (question, answer, keywords_str, faq_id))
        connection.commit()
        
        return jsonify({'message': 'FAQ updated successfully'})
    except Error as e:
        print(f"Error updating FAQ: {e}")
        return jsonify({'error': 'Failed to update FAQ'}), 500
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get chat analytics"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        # Total queries
        cursor.execute("SELECT COUNT(*) as total FROM queries")
        total_queries = cursor.fetchone()['total']
        
        # Queries today
        cursor.execute("SELECT COUNT(*) as total FROM queries WHERE DATE(asked_at) = CURDATE()")
        queries_today = cursor.fetchone()['total']
        
        # Average confidence
        cursor.execute("SELECT AVG(confidence_score) as avg_confidence FROM responses")
        avg_confidence = cursor.fetchone()['avg_confidence'] or 0
        
        # Most asked questions
        cursor.execute("""
            SELECT q.question, COUNT(*) as count 
            FROM queries q 
            GROUP BY q.question 
            ORDER BY count DESC 
            LIMIT 5
        """)
        top_questions = cursor.fetchall()
        
        return jsonify({
            'total_queries': total_queries,
            'queries_today': queries_today,
            'avg_confidence': round(float(avg_confidence), 2),
            'top_questions': top_questions
        })
    except Error as e:
        print(f"Error fetching analytics: {e}")
        return jsonify({'error': 'Failed to fetch analytics'}), 500
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
