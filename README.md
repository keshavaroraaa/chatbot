# AI Chatbot for College Enquiry System

A web-based AI chatbot that provides instant and accurate responses to college-related queries using Natural Language Processing (NLP).

## Team Members
1. Keshav Arora - Frontend Design
2. Arihant Jain - Backend Development
3. Hiranay Rao - AI Module
4. Sanaa Jain - Database Management

## Project Overview

This system provides an efficient and user-friendly solution for handling college enquiries using AI. The chatbot can answer questions about:
- Available courses
- Admission process
- Fee structure
- Campus facilities
- Placement records
- Hostel facilities
- Eligibility criteria
- Academic sessions

## Features

### User Features
- Interactive chat interface
- Instant AI-powered responses
- Quick question buttons
- Chat history
- Mobile responsive design

### Admin Features
- Add new FAQs
- Update existing FAQs
- Delete FAQs
- Manage keywords for better matching

## Technology Stack

### Frontend
- HTML5
- CSS3 (with modern animations)
- JavaScript (ES6+)

### Backend
- Python 3.8+
- Flask (Web Framework)
- Simple NLP (Keyword-based matching)

### Database
- MySQL
- Schema includes: Users, Queries, FAQs, Responses, Chat History

## File Structure

```
college-chatbot/
├── index.html              # Main HTML file
├── styles.css              # Stylesheet with modern design
├── script.js               # Frontend JavaScript logic
├── app.py                  # Flask backend application
├── database_schema.sql     # MySQL database schema
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- MySQL Server 8.0 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Step 1: Clone or Download
Download all project files to a directory on your computer.

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Setup Database
1. Start MySQL server
2. Open MySQL command line or MySQL Workbench
3. Run the database_schema.sql file:
```sql
source database_schema.sql
```

### Step 4: Run the Application

#### Option A: Frontend Only (No Backend)
Simply open `index.html` in your web browser. The chatbot will work with client-side JavaScript.

#### Option B: Full Stack (With Backend)
1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

## Usage Guide

### For Students/Users

1. **Start Chatting**
   - Type your question in the input box
   - Or click on quick question buttons
   - Press Enter or click Send button

2. **Get Instant Responses**
   - AI analyzes your question
   - Matches with FAQ database
   - Returns most relevant answer

3. **Clear History**
   - Click "Clear History" button to reset chat

### For Admins

1. **Access Admin Panel**
   - Click on "Admin" tab in navigation

2. **Add New FAQ**
   - Click "+ Add New FAQ" button
   - Enter question, answer, and keywords
   - Click "Save FAQ"

3. **Manage FAQs**
   - View all existing FAQs
   - Delete FAQs using trash icon

## NLP Processing

The chatbot uses a simple but effective keyword-based NLP approach:

1. **Text Normalization**
   - Converts to lowercase
   - Removes special characters
   - Removes extra spaces

2. **Tokenization**
   - Splits text into words
   - Filters stop words

3. **Keyword Matching**
   - Exact word matches (higher score)
   - Partial matches (lower score)
   - Phrase matching (highest score)

4. **Confidence Scoring**
   - Calculates similarity score
   - Returns best match above threshold
   - Falls back to default message if no match

## Database Schema

### Tables
- **users**: Store user information
- **queries**: Store all user queries
- **faqs**: Store FAQ questions and answers
- **responses**: Store bot responses
- **chat_history**: Store conversation history
- **admins**: Store admin credentials

### Relationships
- User → submits → Query
- Query → matches → FAQ
- FAQ → generates → Response

## API Endpoints

### POST /api/chat
Send a message and get response
```json
{
  "message": "What courses are available?"
}
```

### GET /api/faqs
Get all FAQs

### POST /api/faqs
Add new FAQ
```json
{
  "question": "Your question",
  "answer": "Your answer",
  "keywords": ["keyword1", "keyword2"]
}
```

### DELETE /api/faqs/<id>
Delete FAQ by ID

### PUT /api/faqs/<id>
Update FAQ by ID

## Future Enhancements

1. **Voice Chatbot**
   - Speech-to-text input
   - Text-to-speech output

2. **Multilingual Support**
   - Hindi, Tamil, Telugu support
   - Auto language detection

3. **Mobile App**
   - Native Android app
   - Native iOS app

4. **Advanced NLP**
   - Implement NLTK or spaCy
   - Intent classification
   - Entity recognition

5. **Analytics Dashboard**
   - Track popular queries
   - Monitor response accuracy
   - User engagement metrics

## Troubleshooting

### Issue: Chatbot not responding
**Solution**: Check if all files are in the same directory and JavaScript is enabled in your browser.

### Issue: Flask server not starting
**Solution**: 
- Ensure Python is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`
- Check if port 5000 is available

### Issue: Database connection error
**Solution**:
- Ensure MySQL is running
- Check database credentials
- Verify database schema is created

## Performance Optimization

- Frontend uses CSS animations for smooth UX
- Lazy loading of chat history
- Debounced search in admin panel
- Indexed database queries
- Cached FAQ responses

## Security Features

- Input sanitization
- SQL injection prevention
- XSS protection
- CORS configuration
- Admin authentication (to be implemented)

## Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers supported

## Credits

Developed by:
- Keshav Arora
- Arihant Jain
- Hiranay Rao
- Sanaa Jain

## License

This project is created for educational purposes as part of a college project.

## Contact

For any queries or support, please contact the team members through your college communication channels.

---

**Note**: This is a prototype version. For production deployment, additional security measures and optimizations are recommended.
