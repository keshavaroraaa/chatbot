// FAQ Database with keywords for NLP matching
let faqDatabase = [
    {
        id: 1,
        question: "What courses are available?",
        answer: "We offer various undergraduate and postgraduate programs including Computer Science, Information Technology, Electronics, Mechanical Engineering, Civil Engineering, Business Administration, and Commerce. Each program is designed to provide industry-relevant skills.",
        keywords: ["course", "courses", "program", "programs", "degree", "available", "offer", "study", "what can i study"]
    },
    {
        id: 2,
        question: "What is the admission process?",
        answer: "The admission process involves: 1) Fill out the online application form on our website, 2) Submit required documents (10th & 12th mark sheets, ID proof), 3) Appear for entrance test (if applicable), 4) Attend counseling session, 5) Pay admission fees. The entire process takes 2-3 weeks.",
        keywords: ["admission", "apply", "application", "enroll", "enrollment", "join", "how to get admitted", "process", "procedure", "steps"]
    },
    {
        id: 3,
        question: "What are the fees?",
        answer: "Fee structure varies by program: Engineering courses: ₹80,000-₹1,20,000 per year, Management courses: ₹60,000-₹90,000 per year, Commerce courses: ₹40,000-₹60,000 per year. Scholarship opportunities are available for meritorious students.",
        keywords: ["fee", "fees", "cost", "price", "tuition", "payment", "charges", "expensive", "how much", "scholarship"]
    },
    {
        id: 4,
        question: "Tell me about campus facilities",
        answer: "Our campus includes modern computer labs with latest software, well-equipped library with 50,000+ books, sports complex with indoor and outdoor facilities, hostel accommodation for boys and girls, cafeteria serving hygienic food, Wi-Fi enabled campus, and seminar halls with audio-visual equipment.",
        keywords: ["facility", "facilities", "campus", "infrastructure", "lab", "library", "hostel", "accommodation", "sports", "cafeteria", "wifi"]
    },
    {
        id: 5,
        question: "What is the placement record?",
        answer: "Our college has a strong placement record with 85% students placed in top companies. Average package is ₹4.5 LPA, highest package reaches ₹12 LPA. We have tie-ups with companies like TCS, Infosys, Wipro, Cognizant, and many startups. Regular training and internship opportunities are provided.",
        keywords: ["placement", "placements", "job", "jobs", "recruit", "recruitment", "company", "companies", "package", "salary", "career"]
    },
    {
        id: 6,
        question: "Is there a hostel facility?",
        answer: "Yes, we provide separate hostel facilities for boys and girls with 24/7 security, mess facility serving nutritious meals, Wi-Fi connectivity, recreation rooms, and study areas. Hostel fees range from ₹40,000-₹60,000 per year including accommodation and meals.",
        keywords: ["hostel", "accommodation", "stay", "residence", "room", "mess", "boarding", "living"]
    },
    {
        id: 7,
        question: "What are the eligibility criteria?",
        answer: "Eligibility varies by program: For Engineering - 10+2 with Physics, Chemistry, Maths (minimum 50% marks), For Management - Graduation in any discipline (minimum 50% marks), For Commerce - 10+2 in Commerce stream (minimum 45% marks). Entrance test scores may be required.",
        keywords: ["eligibility", "eligible", "criteria", "requirement", "requirements", "qualify", "qualification", "marks", "percentage"]
    },
    {
        id: 8,
        question: "When does the academic session start?",
        answer: "The academic session typically starts in August for undergraduate programs and July-August for postgraduate programs. Admissions usually open in April-May. Please check our website for exact dates and deadlines.",
        keywords: ["session", "start", "begin", "when", "date", "academic year", "semester", "classes", "academic calendar"]
    }
];

// Store chat history
let chatHistory = [];

// Simple NLP - Keyword matching and similarity scoring
class SimpleChatbot {
    constructor(faqDatabase) {
        this.faqDatabase = faqDatabase;
    }

    // Normalize text for processing
    normalizeText(text) {
        return text.toLowerCase()
            .replace(/[^\w\s]/g, ' ')
            .replace(/\s+/g, ' ')
            .trim();
    }

    // Calculate similarity score between query and FAQ
    calculateScore(query, faq) {
        const queryWords = this.normalizeText(query).split(' ');
        const keywords = faq.keywords.map(k => this.normalizeText(k));
        
        let score = 0;
        
        // Check for exact keyword matches
        for (const keyword of keywords) {
            const keywordWords = keyword.split(' ');
            
            // Multi-word keyword matching
            if (keywordWords.length > 1) {
                if (this.normalizeText(query).includes(keyword)) {
                    score += 10; // Higher score for phrase matches
                }
            }
            
            // Single word matching
            for (const queryWord of queryWords) {
                if (queryWord.length < 3) continue; // Skip very short words
                
                for (const keywordWord of keywordWords) {
                    if (queryWord === keywordWord) {
                        score += 5; // Exact match
                    } else if (keywordWord.includes(queryWord) || queryWord.includes(keywordWord)) {
                        score += 2; // Partial match
                    }
                }
            }
        }
        
        return score;
    }

    // Find best matching FAQ
    findBestMatch(query) {
        let bestMatch = null;
        let highestScore = 0;
        
        for (const faq of this.faqDatabase) {
            const score = this.calculateScore(query, faq);
            
            if (score > highestScore) {
                highestScore = score;
                bestMatch = faq;
            }
        }
        
        // Only return if score is above threshold
        if (highestScore >= 5) {
            return bestMatch;
        }
        
        return null;
    }

    // Get response for query
    getResponse(query) {
        const match = this.findBestMatch(query);
        
        if (match) {
            return match.answer;
        } else {
            return "I'm sorry, I couldn't find information about that. Could you please rephrase your question or try asking about:\n• Available courses\n• Admission process\n• Fee structure\n• Campus facilities\n• Placements\n• Hostel facilities";
        }
    }
}

// Initialize chatbot
const chatbot = new SimpleChatbot(faqDatabase);

// DOM Elements
const messagesContainer = document.getElementById('messagesContainer');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const clearChatBtn = document.getElementById('clearChatBtn');
const navLinks = document.querySelectorAll('.nav-link');
const pages = document.querySelectorAll('.page');
const quickBtns = document.querySelectorAll('.quick-btn');

// Admin elements
const addFaqBtn = document.getElementById('addFaqBtn');
const faqForm = document.getElementById('faqForm');
const cancelFaqBtn = document.getElementById('cancelFaqBtn');
const saveFaqBtn = document.getElementById('saveFaqBtn');
const faqList = document.getElementById('faqList');
const faqQuestion = document.getElementById('faqQuestion');
const faqAnswer = document.getElementById('faqAnswer');
const faqKeywords = document.getElementById('faqKeywords');

// Format time
function formatTime() {
    const now = new Date();
    return now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
}

// Add message to chat
function addMessage(text, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
    
    const avatarDiv = document.createElement('div');
    avatarDiv.className = `message-avatar ${isUser ? 'user-avatar' : 'bot-avatar'}`;
    avatarDiv.textContent = isUser ? 'You' : 'AI';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';
    textDiv.textContent = text;
    
    const timeDiv = document.createElement('div');
    timeDiv.className = 'message-time';
    timeDiv.textContent = formatTime();
    
    contentDiv.appendChild(textDiv);
    contentDiv.appendChild(timeDiv);
    
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);
    
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    
    // Store in history
    chatHistory.push({
        text: text,
        isUser: isUser,
        time: formatTime()
    });
}

// Show typing indicator
function showTypingIndicator() {
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message bot-message';
    typingDiv.id = 'typing-indicator';
    
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar bot-avatar';
    avatarDiv.textContent = 'AI';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const indicatorDiv = document.createElement('div');
    indicatorDiv.className = 'message-text typing-indicator';
    indicatorDiv.innerHTML = '<div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div>';
    
    contentDiv.appendChild(indicatorDiv);
    typingDiv.appendChild(avatarDiv);
    typingDiv.appendChild(contentDiv);
    
    messagesContainer.appendChild(typingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Remove typing indicator
function removeTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) {
        indicator.remove();
    }
}

// Handle send message
function sendMessage() {
    const message = messageInput.value.trim();
    
    if (!message) return;
    
    // Add user message
    addMessage(message, true);
    messageInput.value = '';
    messageInput.style.height = 'auto';
    
    // Show typing indicator
    showTypingIndicator();
    
    // Simulate processing delay
    setTimeout(() => {
        removeTypingIndicator();
        
        // Get bot response
        const response = chatbot.getResponse(message);
        addMessage(response, false);
    }, 800 + Math.random() * 700);
}

// Event Listeners
sendBtn.addEventListener('click', sendMessage);

messageInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

// Auto-resize textarea
messageInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 120) + 'px';
});

// Clear chat
clearChatBtn.addEventListener('click', () => {
    if (confirm('Are you sure you want to clear chat history?')) {
        messagesContainer.innerHTML = '';
        chatHistory = [];
        
        // Add welcome message again
        addMessage("Hello! I'm your College AI Assistant. I can help you with admissions, courses, fees, campus facilities, and more. What would you like to know?", false);
    }
});

// Quick question buttons
quickBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const question = btn.dataset.question;
        messageInput.value = question;
        sendMessage();
    });
});

// Page navigation
navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        
        const targetPage = link.dataset.page;
        
        // Update active nav link
        navLinks.forEach(l => l.classList.remove('active'));
        link.classList.add('active');
        
        // Show target page
        pages.forEach(page => page.classList.remove('active'));
        document.getElementById(`${targetPage}-page`).classList.add('active');
        
        // Render FAQ list if admin page
        if (targetPage === 'admin') {
            renderFaqList();
        }
    });
});

// Admin Functions
function renderFaqList() {
    faqList.innerHTML = '';
    
    faqDatabase.forEach(faq => {
        const faqItem = document.createElement('div');
        faqItem.className = 'faq-item';
        
        faqItem.innerHTML = `
            <div class="faq-item-header">
                <div class="faq-item-content">
                    <div class="faq-question">${faq.question}</div>
                    <div class="faq-answer">${faq.answer}</div>
                    <div class="faq-keywords">
                        ${faq.keywords.slice(0, 5).map(keyword => 
                            `<span class="keyword-tag">${keyword}</span>`
                        ).join('')}
                    </div>
                </div>
                <div class="faq-actions">
                    <button class="icon-btn delete" onclick="deleteFaq(${faq.id})">🗑️</button>
                </div>
            </div>
        `;
        
        faqList.appendChild(faqItem);
    });
}

// Show/hide FAQ form
addFaqBtn.addEventListener('click', () => {
    faqForm.style.display = 'block';
    faqForm.scrollIntoView({ behavior: 'smooth' });
});

cancelFaqBtn.addEventListener('click', () => {
    faqForm.style.display = 'none';
    faqQuestion.value = '';
    faqAnswer.value = '';
    faqKeywords.value = '';
});

// Save new FAQ
saveFaqBtn.addEventListener('click', () => {
    const question = faqQuestion.value.trim();
    const answer = faqAnswer.value.trim();
    const keywords = faqKeywords.value.trim().split(',').map(k => k.trim()).filter(k => k);
    
    if (!question || !answer || keywords.length === 0) {
        alert('Please fill all fields!');
        return;
    }
    
    // Add to database
    const newFaq = {
        id: faqDatabase.length > 0 ? Math.max(...faqDatabase.map(f => f.id)) + 1 : 1,
        question: question,
        answer: answer,
        keywords: keywords
    };
    
    faqDatabase.push(newFaq);
    
    // Reset form
    faqForm.style.display = 'none';
    faqQuestion.value = '';
    faqAnswer.value = '';
    faqKeywords.value = '';
    
    // Refresh list
    renderFaqList();
    
    // Update chatbot
    chatbot.faqDatabase = faqDatabase;
    
    alert('FAQ added successfully!');
});

// Delete FAQ
function deleteFaq(id) {
    if (confirm('Are you sure you want to delete this FAQ?')) {
        faqDatabase = faqDatabase.filter(faq => faq.id !== id);
        chatbot.faqDatabase = faqDatabase;
        renderFaqList();
    }
}

// Make deleteFaq globally accessible
window.deleteFaq = deleteFaq;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    renderFaqList();
});
