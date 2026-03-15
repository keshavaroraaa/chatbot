# Quick Start Guide - College Enquiry Chatbot

## 🚀 Getting Started in 5 Minutes

### Option 1: Quick Demo (No Installation Required)

**Just want to see it work?**

1. Open `index.html` directly in your web browser
2. Start chatting immediately!
3. The chatbot works entirely in the browser with JavaScript

**Features available:**
- ✅ Chat interface
- ✅ AI responses
- ✅ Admin FAQ management
- ✅ All basic functionality

**Note:** Data won't persist after refresh (no database)

---

### Option 2: Full Setup (With Backend & Database)

**Want the complete experience with database?**

#### Step 1: Install Python (if not installed)
- Download from: https://www.python.org/downloads/
- Install and check: `python --version`

#### Step 2: Install MySQL (if not installed)
- Download from: https://dev.mysql.com/downloads/
- Install MySQL Server
- Remember your root password!

#### Step 3: Setup Database
```bash
# Open MySQL Command Line Client or MySQL Workbench
# Login with your credentials
# Run this command:
source database_schema.sql
```

Or manually:
```sql
CREATE DATABASE college_chatbot;
USE college_chatbot;
-- Copy and paste the entire database_schema.sql content
```

#### Step 4: Install Python Dependencies
```bash
# Open terminal/command prompt in project folder
pip install -r requirements.txt
```

If you get an error, try:
```bash
pip install Flask flask-cors mysql-connector-python python-dotenv
```

#### Step 5: Configure Database Connection
Edit `app_with_db.py` and update these lines:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',           # Your MySQL username
    'password': 'yourpass',   # Your MySQL password
    'database': 'college_chatbot'
}
```

#### Step 6: Run the Application
```bash
python app_with_db.py
```

You should see:
```
* Running on http://0.0.0.0:5000
```

#### Step 7: Open in Browser
```
http://localhost:5000
```

---

## 📁 Which Files Do You Need?

### Minimum Files (Browser-Only Version):
```
✓ index.html
✓ styles.css
✓ script.js
```
Just double-click `index.html`

### Full Version (With Backend):
```
✓ index.html
✓ styles.css
✓ script.js
✓ app.py (simple version) OR app_with_db.py (database version)
✓ requirements.txt
✓ database_schema.sql (if using database)
✓ README.md (documentation)
```

---

## 🎯 Quick Testing

### Test Questions to Try:
1. "What courses are available?"
2. "Tell me about the admission process"
3. "What are the fees?"
4. "Do you have hostel facilities?"
5. "When does the session start?"

### Admin Features to Test:
1. Click "Admin" tab
2. Click "+ Add New FAQ"
3. Add a custom FAQ with keywords
4. See it appear in the list
5. Test it by asking a question
6. Delete it when done

---

## ⚙️ Configuration Options

### Simple Backend (app.py)
- No database required
- FAQs stored in memory
- Perfect for testing
- Data resets on restart

### Full Backend (app_with_db.py)
- MySQL database required
- Persistent data storage
- Analytics tracking
- Production-ready

### Frontend Only
- Open index.html directly
- No server needed
- Works offline
- Limited to browser storage

---

## 🐛 Common Issues & Solutions

### Issue: "Port 5000 already in use"
**Solution:**
```bash
# Change port in app.py:
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001 instead
```

### Issue: "Module not found: Flask"
**Solution:**
```bash
pip install Flask
# or
python -m pip install Flask
```

### Issue: "Can't connect to MySQL"
**Solution:**
- Check MySQL is running: `mysql --version`
- Verify username/password in app_with_db.py
- Make sure database was created: `SHOW DATABASES;`

### Issue: "CSS not loading"
**Solution:**
- Check all files are in the same folder
- Check file names match exactly (case-sensitive)

### Issue: "Chatbot not responding"
**Solution:**
- Open browser console (F12)
- Check for JavaScript errors
- Verify all files are loaded

---

## 📊 Project Structure Explained

```
college-chatbot/
│
├── 🌐 Frontend Files
│   ├── index.html          # Main page structure
│   ├── styles.css          # Design and styling
│   └── script.js           # Chat logic & NLP
│
├── 🐍 Backend Files
│   ├── app.py              # Simple Flask server
│   ├── app_with_db.py      # Full Flask server with MySQL
│   └── requirements.txt    # Python dependencies
│
├── 🗄️ Database Files
│   └── database_schema.sql # MySQL database structure
│
└── 📖 Documentation
    ├── README.md           # Full documentation
    └── QUICKSTART.md       # This file
```

---

## 💡 Tips for Your Project Presentation

### Demo Flow:
1. **Start with user perspective:**
   - Open chat page
   - Ask 2-3 questions
   - Show instant responses
   - Demonstrate quick question buttons

2. **Show admin capabilities:**
   - Switch to Admin tab
   - Add a new FAQ
   - Show it in the list
   - Test it by asking related question

3. **Explain the technology:**
   - Show the code structure
   - Explain NLP keyword matching
   - Display database schema diagram
   - Discuss scalability

### Talking Points:
- "Uses simple but effective NLP"
- "Fully responsive design"
- "Real-time FAQ management"
- "Can be extended with advanced AI"
- "Production-ready architecture"

---

## 🔄 What Each Team Member Should Know

### Keshav Arora (Frontend):
- **Files:** index.html, styles.css
- **Focus:** UI/UX design, responsive layout
- **Demo:** Show color scheme, animations, mobile view

### Arihant Jain (Backend):
- **Files:** app.py, app_with_db.py
- **Focus:** Flask routes, API endpoints
- **Demo:** Show Postman/API calls, server logs

### Hiranay Rao (AI Module):
- **Files:** script.js (NLP functions), app.py (NLP class)
- **Focus:** Keyword matching, scoring algorithm
- **Demo:** Explain similarity calculation

### Sanaa Jain (Database):
- **Files:** database_schema.sql
- **Focus:** Table structure, relationships, queries
- **Demo:** Show database in MySQL Workbench, explain ERD

---

## 🚀 Next Steps After Setup

1. **Customize FAQs:**
   - Add your college-specific information
   - Update keywords for better matching
   - Test with real questions

2. **Test Thoroughly:**
   - Try various question formats
   - Test edge cases
   - Check mobile responsiveness

3. **Enhance Design:**
   - Add your college logo
   - Change color scheme
   - Add custom branding

4. **Prepare Presentation:**
   - Take screenshots
   - Record demo video
   - Prepare talking points

---

## 📞 Need Help?

### Resources:
- README.md - Full documentation
- Comments in code - Inline explanations
- Flask docs: https://flask.palletsprojects.com/
- MySQL docs: https://dev.mysql.com/doc/

### Troubleshooting Checklist:
- ✓ Python installed?
- ✓ MySQL installed and running?
- ✓ All files in same folder?
- ✓ Dependencies installed?
- ✓ Database created?
- ✓ Correct MySQL credentials?
- ✓ Port 5000 available?

---

## ✅ Final Checklist Before Presentation

- [ ] All files present and organized
- [ ] Application runs without errors
- [ ] Database populated with FAQs
- [ ] Tested on different browsers
- [ ] Prepared demo script
- [ ] Screenshots ready
- [ ] Each team member knows their part
- [ ] Backup plan if live demo fails

---

**Good luck with your presentation! 🎉**

For detailed information, see README.md
For database structure, see database_schema.sql
