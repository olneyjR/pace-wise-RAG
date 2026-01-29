"""
PaceWise Streamlit Application
Modern UI for running and marathon training RAG system
"""

import streamlit as st
import os
from rag_engine import RunningRAGEngine

# Page configuration
st.set_page_config(
    page_title="PaceWise - Running Training Consensus",
    page_icon="🏃",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for athletic theme (blue-green gradient)
st.markdown("""
<style>
    /* Main gradient background - lighter athletic theme */
    .main {
        background: linear-gradient(135deg, #dbeafe 0%, #d1fae5 100%);
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(90deg, #1e40af, #059669);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        font-weight: 700;
    }
    
    .main-header p {
        color: #e0f2fe;
        font-size: 1.1rem;
        margin: 0;
    }
    
    /* Stats cards */
    .stats-container {
        display: flex;
        gap: 1rem;
        margin-bottom: 2rem;
    }
    
    .stat-card {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        flex: 1;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #1e40af;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        color: #6b7280;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Response styling */
    .response-box {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
        border-left: 4px solid #10b981;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .safety-warning {
        background: #fef3c7;
        border-left-color: #f59e0b;
        border-left-width: 4px;
        border-left-style: solid;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    
    /* Source citations */
    .source-item {
        background: #f3f4f6;
        padding: 0.75rem;
        margin: 0.5rem 0;
        border-radius: 4px;
        font-size: 0.9rem;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #1e40af, #059669);
        color: white;
        font-weight: 600;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 6px;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: #f9fafb;
    }
    
    /* Input fields */
    .stTextInput > div > div > input {
        border-radius: 6px;
    }
    
    .stTextArea > div > div > textarea {
        border-radius: 6px;
    }
</style>
""", unsafe_allow_html=True)

def initialize_rag_engine():
    """Initialize the RAG engine with Groq API key"""
    try:
        # Try to get API key from Streamlit secrets (for cloud deployment)
        groq_api_key = st.secrets.get("GROQ_API_KEY")
        
        if not groq_api_key:
            # Fall back to environment variable (for local development)
            groq_api_key = os.getenv("GROQ_API_KEY")
        
        if not groq_api_key:
            st.error("⚠️ Groq API key not found. Please configure it in Streamlit secrets or environment variables.")
            st.info("""
            **Setup Instructions:**
            1. Get your Groq API key from https://console.groq.com
            2. For local development: Create `.streamlit/secrets.toml` and add: `GROQ_API_KEY = "your_key"`
            3. For Streamlit Cloud: Add the key in Settings → Secrets
            """)
            st.stop()
        
        # Initialize RAG engine
        engine = RunningRAGEngine(groq_api_key=groq_api_key)
        return engine
    
    except Exception as e:
        st.error(f"Error initializing RAG engine: {str(e)}")
        st.stop()

def render_header():
    """Render application header"""
    st.markdown("""
    <div class="main-header">
        <h1>🏃 PaceWise</h1>
        <p>Running & Marathon Training Consensus Engine</p>
    </div>
    """, unsafe_allow_html=True)

def render_stats():
    """Render statistics dashboard"""
    st.markdown("""
    <div class="stats-container">
        <div class="stat-card">
            <div class="stat-number">150+</div>
            <div class="stat-label">Training Discussions</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">600+</div>
            <div class="stat-label">Runner Experiences</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">15+</div>
            <div class="stat-label">Topics Covered</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar():
    """Render sidebar with information and examples"""
    with st.sidebar:
        st.markdown("### About PaceWise")
        st.markdown("""
        PaceWise aggregates peer experiences from running communities to help you:
        
        ▸ Build effective training plans  
        ▸ Prevent and manage injuries  
        ▸ Optimize race day nutrition  
        ▸ Learn proven pacing strategies  
        ▸ Understand Lydiard training method
        """)
        
        st.markdown("---")
        
        st.markdown("### Example Queries")
        examples = [
            "How should I build weekly mileage for marathon training?",
            "What are Lydiard hill circuits?",
            "Best fueling strategy for marathon?",
            "How to prevent IT band syndrome?",
            "Marathon pacing: even splits vs negative splits?",
            "What is Lydiard base building phase?",
            "Training plan for first 5K?",
            "How to taper before marathon?"
        ]
        
        for example in examples:
            if st.button(example, key=f"example_{example[:20]}"):
                st.session_state.query_text_area = example

        
        st.markdown("---")
        
        st.markdown("### Coverage")
        st.markdown("""
        **Distance Categories:**  
        ▸ 1-Mile to 5K (beginners)  
        ▸ 10K to Half Marathon  
        ▸ Marathon (26.2 miles)  
        ▸ Ultra Marathon (50K+)
        
        **Training Methods:**  
        ▸ Lydiard Method (all phases)  
        ▸ Base Building  
        ▸ Speed Work & Intervals  
        ▸ Long Run Strategies
        
        **Topics:**  
        ▸ Injury Prevention  
        ▸ Nutrition & Hydration  
        ▸ Race Day Preparation  
        ▸ Mental Strategies
        """)
        
        st.markdown("---")
        
        st.markdown("### ⚠️ Important Notice")
        st.warning("""
        This system provides peer experiences only - NOT medical or professional coaching advice.
        
        Always consult qualified professionals for personalized guidance.
        """)

def main():
    """Main application logic"""
    
    # Render header and stats
    render_header()
    render_stats()
    
    # Render sidebar
    render_sidebar()
    
    # Initialize RAG engine
    if 'rag_engine' not in st.session_state:
        with st.spinner("Loading PaceWise RAG engine..."):
            st.session_state.rag_engine = initialize_rag_engine()
    
    engine = st.session_state.rag_engine
    
    # Main query interface
    st.markdown("### Ask Your Running Question")
    
    # Initialize session state for query input
    if 'query_input' not in st.session_state:
        st.session_state.query_input = ""
    
    # Text input with session state
    query = st.text_area(
        "Enter your question about running, training, or marathon preparation:",
        value=st.session_state.query_input,
        height=100,
        placeholder="Example: How should I structure my weekly mileage for marathon training?",
        key="query_text_area"
    )
    
    # Clear session state after loading into text area
    #if st.session_state.query_input:
     #   st.session_state.query_input = ""
    
    col1, col2 = st.columns([1, 5])
    with col1:
        submit_button = st.button("Get Answer", type="primary")
    with col2:
        if st.button("Clear"):
            st.rerun()
    
    # Process query
    if submit_button and query:
        with st.spinner("Searching runner experiences..."):
            result = engine.query(query)
        
        # Display safety warning if triggered
        if result.get('safety_triggered'):
            st.markdown(f"""
            <div class="safety-warning">
                {result['answer']}
            </div>
            """, unsafe_allow_html=True)
        else:
            # Display answer
            st.markdown("### Answer")
            st.markdown(f"""
            <div class="response-box">
                {result['answer']}
            </div>
            """, unsafe_allow_html=True)
            
            # Display sources
            if result.get('sources'):
                st.markdown("### Sources")
                st.markdown("*Information synthesized from these discussions:*")
                
                for source in result['sources']:
                    st.markdown(f"""
                    <div class="source-item">
                        <strong>Thread:</strong> {source['title']}<br>
                        <strong>Community:</strong> r/{source['subreddit']}<br>
                        <strong>ID:</strong> {source['thread_id']}
                    </div>
                    """, unsafe_allow_html=True)
    
    elif submit_button and not query:
        st.warning("Please enter a question to get started.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #6b7280; font-size: 0.9rem;">
        PaceWise - Powered by Groq (Llama 3.3 70B) • ChromaDB • LangChain<br>
        Data from running communities • Built with Streamlit
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
