import streamlit as st
import time
import re
from typing import List, Dict, Any
from datetime import datetime

# Configure page
st.set_page_config(
    page_title="Company Intelligence Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    
    .user-message {
        background-color: #f0f2f6;
        border-left-color: #667eea;
    }
    
    .bot-message {
        background-color: #e8f4fd;
        border-left-color: #1f77b4;
    }
    
    .system-message {
        background-color: #fff3cd;
        border-left-color: #ffc107;
        font-style: italic;
    }
    
    .company-tag {
        background-color: #667eea;
        color: white;
        padding: 0.2rem 0.5rem;
        border-radius: 15px;
        font-size: 0.8rem;
        margin: 0.2rem;
        display: inline-block;
    }
    
    .stTextInput > div > div > input {
        border-radius: 20px;
    }
    
    .stButton > button {
        border-radius: 20px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

class CompanyChatbot:
    def __init__(self):
        self.summary_styles = {
            "Executive Summary": "High-level overview focusing on key metrics and strategic insights",
            "Technical Analysis": "Detailed technical and operational analysis",
            "Financial Focus": "Emphasis on financial performance and market position",
            "Competitive Analysis": "Market positioning and competitive landscape",
            "Risk Assessment": "Focus on potential risks and challenges"
        }
        
        self.conversation_starters = [
            "Tell me about Apple's recent performance",
            "Compare Tesla and Ford",
            "What are the risks for Netflix?",
            "Analyze Microsoft's market position"
        ]
    
    def extract_companies(self, text: str) -> List[str]:
        """Extract company names from user input using simple pattern matching"""
        # Common company patterns
        company_patterns = [
            r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*(?:\s+(?:Inc|Corp|LLC|Ltd|Co)\.?)?',
            r'\b(?:Apple|Microsoft|Google|Amazon|Tesla|Meta|Netflix|Uber|Airbnb|Spotify)\b'
        ]
        
        companies = []
        for pattern in company_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            companies.extend(matches)
        
        # Remove duplicates and common false positives
        companies = list(set(companies))
        false_positives = ['Hello', 'Thanks', 'Please', 'What', 'How', 'When', 'Where', 'Why']
        companies = [c for c in companies if c not in false_positives]
        
        return companies[:5]  # Limit to 5 companies
    
    def generate_response(self, user_input: str, style: str) -> Dict[str, Any]:
        """Generate chatbot response based on user input and selected style"""
        companies = self.extract_companies(user_input)
        
        # Simulate processing time
        time.sleep(1)
        
        # Handle greetings and casual conversation
        greetings = ['hello', 'hi', 'hey', 'good morning', 'good afternoon']
        if any(greeting in user_input.lower() for greeting in greetings):
            return {
                'type': 'greeting',
                'message': "Hello! I'm your Company Intelligence Assistant. I can help you analyze companies, provide summaries in different styles, and answer questions about business insights. Try asking me about a company!",
                'companies': [],
                'suggestions': self.conversation_starters
            }
        
        # Handle questions without company names
        if not companies:
            if '?' in user_input:
                return {
                    'type': 'clarification',
                    'message': "I'd be happy to help! Could you specify which company or companies you'd like me to analyze? For example, you could ask about 'Apple's performance' or 'Tesla vs Ford comparison'.",
                    'companies': [],
                    'suggestions': self.conversation_starters
                }
            else:
                return {
                    'type': 'general',
                    'message': "I understand you're interested in business analysis. Please mention specific company names so I can provide detailed insights using my analysis capabilities.",
                    'companies': [],
                    'suggestions': self.conversation_starters
                }
        
        # Generate company analysis response
        response_message = self.generate_company_analysis(companies, style, user_input)
        
        return {
            'type': 'analysis',
            'message': response_message,
            'companies': companies,
            'suggestions': [
                f"Compare {companies[0]} with competitors",
                f"Risk analysis for {companies[0]}",
                f"Financial trends for {companies[0]}",
                "Switch to different analysis style"
            ]
        }
    
    def generate_company_analysis(self, companies: List[str], style: str, original_query: str) -> str:
        """Generate mock company analysis based on style"""
        company_list = ", ".join(companies)
        
        style_templates = {
            "Executive Summary": f"""
**Executive Summary for {company_list}**

Based on recent market data and performance indicators:

• **Market Position**: Strong competitive positioning with significant market share
• **Financial Health**: Robust revenue growth and healthy profit margins
• **Strategic Initiatives**: Active investment in innovation and market expansion
• **Key Metrics**: Above-industry-average performance in key operational areas
• **Outlook**: Positive trajectory with identified growth opportunities

*This analysis is based on publicly available information and market trends.*
            """,
            
            "Technical Analysis": f"""
**Technical Analysis for {company_list}**

**Operational Metrics:**
• Technology infrastructure and digital transformation progress
• R&D investment levels and innovation pipeline
• Operational efficiency and process optimization
• Supply chain resilience and logistics capabilities

**Technical Indicators:**
• System scalability and performance metrics
• Data analytics and AI implementation
• Cybersecurity posture and risk management
• Cloud adoption and digital infrastructure

*Technical assessment based on industry benchmarks and public disclosures.*
            """,
            
            "Financial Focus": f"""
**Financial Analysis for {company_list}**

**Key Financial Metrics:**
• Revenue growth trends and seasonal patterns
• Profit margin analysis and cost structure
• Cash flow generation and liquidity position
• Debt levels and capital structure optimization

**Investment Highlights:**
• Return on investment and shareholder value
• Dividend policy and capital allocation
• Market valuation and peer comparisons
• Financial risk assessment and mitigation

*Financial data based on latest available reports and market analysis.*
            """,
            
            "Competitive Analysis": f"""
**Competitive Analysis for {company_list}**

**Market Positioning:**
• Competitive advantages and differentiation factors
• Market share trends and customer loyalty
• Pricing strategy and value proposition
• Brand strength and market perception

**Competitive Landscape:**
• Key competitors and market dynamics
• Barriers to entry and competitive moats
• Industry trends and disruption risks
• Strategic partnerships and alliances

*Competitive assessment based on market research and industry analysis.*
            """,
            
            "Risk Assessment": f"""
**Risk Assessment for {company_list}**

**Identified Risk Factors:**
• Market volatility and economic sensitivity
• Regulatory compliance and policy changes
• Operational risks and business continuity
• Technology disruption and innovation threats

**Risk Mitigation Strategies:**
• Diversification and portfolio balance
• Contingency planning and crisis management
• Insurance coverage and financial hedging
• Stakeholder communication and transparency

**Risk Rating:** Moderate to Low based on current market conditions

*Risk analysis based on industry standards and regulatory frameworks.*
            """
        }
        
        return style_templates.get(style, style_templates["Executive Summary"])

def main():
    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = CompanyChatbot()
    
    # Initialize chat history
    if 'messages' not in st.session_state:
        st.session_state.messages = []
        # Add welcome message
        st.session_state.messages.append({
            'role': 'system',
            'content': 'Welcome to Company Intelligence Chatbot! I can analyze companies, provide different types of summaries, and help with business insights.',
            'timestamp': datetime.now()
        })
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤖 Company Intelligence Chatbot</h1>
        <p>AI-powered business analysis and insights</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for settings
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Summary style selector
        selected_style = st.selectbox(
            "Analysis Style",
            options=list(st.session_state.chatbot.summary_styles.keys()),
            help="Choose the type of analysis you prefer"
        )
        
        st.markdown(f"**Current Style:** {selected_style}")
        st.markdown(f"*{st.session_state.chatbot.summary_styles[selected_style]}*")
        
        st.divider()
        
        # Chat controls
        st.header("💬 Chat Controls")
        
        if st.button("Clear Chat History", type="secondary"):
            st.session_state.messages = []
            st.session_state.messages.append({
                'role': 'system',
                'content': 'Chat history cleared. How can I help you today?',
                'timestamp': datetime.now()
            })
            st.rerun()
        
        # Quick suggestions
        st.header("💡 Quick Start")
        st.markdown("**Try these examples:**")
        
        for suggestion in st.session_state.chatbot.conversation_starters:
            if st.button(suggestion, key=f"suggestion_{suggestion}", type="secondary"):
                # Add user message
                st.session_state.messages.append({
                    'role': 'user',
                    'content': suggestion,
                    'timestamp': datetime.now()
                })
                
                # Generate and add bot response
                response = st.session_state.chatbot.generate_response(suggestion, selected_style)
                st.session_state.messages.append({
                    'role': 'assistant',
                    'content': response['message'],
                    'companies': response.get('companies', []),
                    'timestamp': datetime.now(),
                    'response_type': response['type']
                })
                st.rerun()
        
        st.divider()
        
        # Statistics
        st.header("📊 Session Stats")
        user_messages = len([m for m in st.session_state.messages if m['role'] == 'user'])
        bot_messages = len([m for m in st.session_state.messages if m['role'] == 'assistant'])
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Your Messages", user_messages)
        with col2:
            st.metric("Bot Responses", bot_messages)
    
    # Main chat interface
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        # Chat history display
        st.subheader("💬 Conversation")
        
        # Create a container for chat messages
        chat_container = st.container()
        
        with chat_container:
            for message in st.session_state.messages:
                timestamp = message['timestamp'].strftime("%H:%M")
                
                if message['role'] == 'system':
                    st.markdown(f"""
                    <div class="chat-message system-message">
                        <strong>🤖 System</strong> <small>({timestamp})</small><br>
                        {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
                
                elif message['role'] == 'user':
                    st.markdown(f"""
                    <div class="chat-message user-message">
                        <strong>👤 You</strong> <small>({timestamp})</small><br>
                        {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
                
                elif message['role'] == 'assistant':
                    companies_html = ""
                    if 'companies' in message and message['companies']:
                        companies_tags = [f'<span class="company-tag">{company}</span>' for company in message['companies']]
                        companies_html = f"<br><strong>Companies:</strong> {''.join(companies_tags)}"
                    
                    st.markdown(f"""
                    <div class="chat-message bot-message">
                        <strong>🤖 Assistant</strong> <small>({timestamp})</small>{companies_html}<br>
                        {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
        
        # Chat input
        st.divider()
        
        # Input form
        with st.form(key="chat_form", clear_on_submit=True):
            col_input, col_button = st.columns([4, 1])
            
            with col_input:
                user_input = st.text_input(
                    "Message",
                    placeholder="Ask about companies, request analysis, or just say hello...",
                    label_visibility="collapsed"
                )
            
            with col_button:
                submit_button = st.form_submit_button("Send", type="primary")
        
        # Process user input
        if submit_button and user_input:
            # Add user message to history
            st.session_state.messages.append({
                'role': 'user',
                'content': user_input,
                'timestamp': datetime.now()
            })
            
            # Show typing indicator
            with st.spinner("🤖 Analyzing..."):
                # Generate bot response
                response = st.session_state.chatbot.generate_response(user_input, selected_style)
                
                # Add bot response to history
                st.session_state.messages.append({
                    'role': 'assistant',
                    'content': response['message'],
                    'companies': response.get('companies', []),
                    'timestamp': datetime.now(),
                    'response_type': response['type']
                })
            
            # Rerun to update the chat display
            st.rerun()
        
        # Help section
        with st.expander("ℹ️ How to use this chatbot"):
            st.markdown("""
            **What I can do:**
            - Analyze individual companies or compare multiple companies
            - Provide summaries in different styles (Executive, Technical, Financial, etc.)
            - Handle casual conversation and answer general questions
            - Extract company names automatically from your messages
            
            **Tips:**
            - Mention specific company names for detailed analysis
            - Try different analysis styles from the sidebar
            - Use the quick start suggestions for examples
            - Ask follow-up questions to dive deeper into specific topics
            
            **Example queries:**
            - "Tell me about Apple's performance"
            - "Compare Tesla and Ford"
            - "What are the risks for Netflix?"
            - "Financial analysis of Microsoft"
            """)

if __name__ == "__main__":
    main()