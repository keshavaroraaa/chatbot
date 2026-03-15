from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import re
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

# FAQ Database
faq_database = [
    {
        "id": 1,
        "question": "What courses are available?",
        "answer": "We offer various undergraduate and postgraduate programs including Computer Science, Information Technology, Electronics, Mechanical Engineering, Civil Engineering, Business Administration, and Commerce. Each program is designed to provide industry-relevant skills.",
        "keywords": ["course", "courses", "program", "programs", "degree", "available", "offer", "study", "what can i study"]
    },
    {
        "id": 2,
        "question": "What is the admission process?",
        "answer": "The admission process involves: 1) Fill out the online application form on our website, 2) Submit required documents (10th & 12th mark sheets, ID proof), 3) Appear for entrance test (if applicable), 4) Attend counseling session, 5) Pay admission fees. The entire process takes 2-3 weeks.",
        "keywords": ["admission", "apply", "application", "enroll", "enrollment", "join", "how to get admitted", "process", "procedure", "steps"]
    },
    {
        "id": 3,
        "question": "What are the fees?",
        "answer": "Fee structure varies by program: Engineering courses: ₹80,000-₹1,20,000 per year, Management courses: ₹60,000-₹90,000 per year, Commerce courses: ₹40,000-₹60,000 per year. Scholarship opportunities are available for meritorious students.",
        "keywords": ["fee", "fees", "cost", "price", "tuition", "payment", "charges", "expensive", "how much", "scholarship"]
    },
    {
        "id": 4,
        "question": "Tell me about campus facilities",
        "answer": "Our campus includes modern computer labs with latest software, well-equipped library with 50,000+ books, sports complex with indoor and outdoor facilities, hostel accommodation for boys and girls, cafeteria serving hygienic food, Wi-Fi enabled campus, and seminar halls with audio-visual equipment.",
        "keywords": ["facility", "facilities", "campus", "infrastructure", "lab", "library", "hostel", "accommodation", "sports", "cafeteria", "wifi"]
    },
    {
        "id": 5,
        "question": "What is the placement record?",
        "answer": "Our college has a strong placement record with 85% students placed in top companies. Average package is ₹4.5 LPA, highest package reaches ₹12 LPA. We have tie-ups with companies like TCS, Infosys, Wipro, Cognizant, and many startups. Regular training and internship opportunities are provided.",
        "keywords": ["placement", "placements", "job", "jobs", "recruit", "recruitment", "company", "companies", "package", "salary", "career"]
    },
    {
        "id": 6,
        "question": "Is there a hostel facility?",
        "answer": "Yes, we provide separate hostel facilities for boys and girls with 24/7 security, mess facility serving nutritious meals, Wi-Fi connectivity, recreation rooms, and study areas. Hostel fees range from ₹40,000-₹60,000 per year including accommodation and meals.",
        "keywords": ["hostel", "accommodation", "stay", "residence", "room", "mess", "boarding", "living"]
    },
    {
        "id": 7,
        "question": "What are the eligibility criteria?",
        "answer": "Eligibility varies by program: For Engineering - 10+2 with Physics, Chemistry, Maths (minimum 50% marks), For Management - Graduation in any discipline (minimum 50% marks), For Commerce - 10+2 in Commerce stream (minimum 45% marks). Entrance test scores may be required.",
        "keywords": ["eligibility", "eligible", "criteria", "requirement", "requirements", "qualify", "qualification", "marks", "percentage"]
    },
    {
        "id": 8,
        "question": "When does the academic session start?",
        "answer": "The academic session typically starts in August for undergraduate programs and July-August for postgraduate programs. Admissions usually open in April-May. Please check our website for exact dates and deadlines.",
        "keywords": ["session", "start", "begin", "when", "date", "academic year", "semester", "classes", "academic calendar"]
    }
]

# Simple NLP Processing Class
class SimpleNLP:
    def __init__(self):
        # Common stop words to filter out
        self.stop_words = {'the', 'is', 'are', 'was', 'were', 'a', 'an', 'and', 'or', 
                          'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
    
    def normalize_text(self, text):
        """Normalize text for processing"""
        # Convert to lowercase
        text = text.lower()
        # Remove special characters except spaces
        text = re.sub(r'[^\w\s]', ' ', text)
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def tokenize(self, text):
        """Split text into words"""
        text = self.normalize_text(text)
        words = text.split()
        # Remove stop words
        words = [w for w in words if w not in self.stop_words and len(w) > 2]
        return words
    
    def calculate_similarity(self, query, faq):
        """Calculate similarity score between query and FAQ"""
        query_tokens = self.tokenize(query)
        query_normalized = self.normalize_text(query)
        
        score = 0
        
        # Check keywords
        for keyword in faq['keywords']:
            keyword_normalized = self.normalize_text(keyword)
            keyword_tokens = keyword_normalized.split()
            
            # Phrase matching (multi-word keywords)
            if len(keyword_tokens) > 1:
                if keyword_normalized in query_normalized:
                    score += 15  # High score for phrase match
            
            # Individual word matching
            for query_token in query_tokens:
                for keyword_token in keyword_tokens:
                    if query_token == keyword_token:
                        score += 8  # Exact word match
                    elif keyword_token in query_token or query_token in keyword_token:
                        score += 3  # Partial match
        
        return score
    
    def find_best_match(self, query, faq_list):
        """Find the best matching FAQ for a query"""
        best_match = None
        highest_score = 0
        
        for faq in faq_list:
            score = self.calculate_similarity(query, faq)
            
            if score > highest_score:
                highest_score = score
                best_match = faq
        
        # Return match only if score is above threshold
        if highest_score >= 8:
            return best_match, highest_score
        
        return None, 0

# Initialize NLP processor
nlp = SimpleNLP()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    # Find best matching FAQ
    match, score = nlp.find_best_match(user_message, faq_database)
    
    if match:
        response = {
            'answer': match['answer'],
            'confidence': min(100, int((score / 30) * 100)),  # Convert to percentage
            'matched_question': match['question']
        }
    else:
        response = {
            'answer': "I'm sorry, I couldn't find information about that. Could you please rephrase your question or try asking about:\n• Available courses\n• Admission process\n• Fee structure\n• Campus facilities\n• Placements\n• Hostel facilities",
            'confidence': 0,
            'matched_question': None
        }
    
    return jsonify(response)

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    """Get all FAQs"""
    return jsonify(faq_database)

@app.route('/api/faqs', methods=['POST'])
def add_faq():
    """Add new FAQ"""
    data = request.json
    
    question = data.get('question', '').strip()
    answer = data.get('answer', '').strip()
    keywords = data.get('keywords', [])
    
    if not question or not answer or not keywords:
        return jsonify({'error': 'Missing required fields'}), 400
    
    # Generate new ID
    new_id = max([faq['id'] for faq in faq_database], default=0) + 1
    
    new_faq = {
        'id': new_id,
        'question': question,
        'answer': answer,
        'keywords': keywords
    }
    
    faq_database.append(new_faq)
    
    return jsonify({'message': 'FAQ added successfully', 'faq': new_faq}), 201

@app.route('/api/faqs/<int:faq_id>', methods=['DELETE'])
def delete_faq(faq_id):
    """Delete FAQ"""
    global faq_database
    
    faq_database = [faq for faq in faq_database if faq['id'] != faq_id]
    
    return jsonify({'message': 'FAQ deleted successfully'})

@app.route('/api/faqs/<int:faq_id>', methods=['PUT'])
def update_faq(faq_id):
    """Update FAQ"""
    data = request.json
    
    for faq in faq_database:
        if faq['id'] == faq_id:
            faq['question'] = data.get('question', faq['question'])
            faq['answer'] = data.get('answer', faq['answer'])
            faq['keywords'] = data.get('keywords', faq['keywords'])
            return jsonify({'message': 'FAQ updated successfully', 'faq': faq})
    
    return jsonify({'error': 'FAQ not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
