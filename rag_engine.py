"""
PaceWise RAG Engine
Core retrieval-augmented generation logic with safety guardrails
"""

import os
from typing import Tuple, Dict, Any
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Load environment variables from .env file
load_dotenv()



# Load environment variables from .env file
load_dotenv()

class RunningRAGEngine:
    """RAG engine for running and marathon training queries with safety guardrails"""
    
    # High-risk keywords that trigger professional referral
    INJURY_RED_FLAGS = [
        'stress fracture', 'cannot walk', 'sharp stabbing pain',
        'swelling won\'t go down', 'possible break', 'broken bone',
        'every run hurts', 'constant pain', 'unable to recover',
        'extreme fatigue', 'chest pain while running',
        'heart racing abnormally', 'dizziness and fainting',
        'severe pain', 'excruciating', 'unbearable pain',
        'can\'t put weight on', 'limping badly', 'acute injury'
    ]
    
    def __init__(self, groq_api_key: str, persist_directory: str = 'chroma_db'):
        """
        Initialize RAG engine with Groq LLM and ChromaDB vector store
        
        Args:
            groq_api_key: Groq API key for LLM access
            persist_directory: Path to ChromaDB storage
        """
        self.groq_api_key = groq_api_key
        self.persist_directory = persist_directory
        
        # Initialize embeddings (same model used in ingestion)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
        
        # Load vector store
        self.vectorstore = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings
        )
        
        # Initialize Groq LLM (Llama 3.3 70B) - PulsePoint style
        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.3,
            max_tokens=1024,
            groq_api_key=groq_api_key
        )
        
        # Define prompt template with safety instructions
        self.prompt_template = self._create_prompt_template()
        
        # Create retrieval chain
        self.qa_chain = self._create_qa_chain()
    
    def _create_prompt_template(self) -> PromptTemplate:
        """
        Create prompt template for running-specific queries
        Includes safety guidelines and citation requirements
        """
        template = """You are a helpful assistant that summarizes peer experiences from running communities. Your role is to synthesize what other runners have shared about their training journeys.

CRITICAL INSTRUCTIONS:
1. Base your answer ONLY on the context provided below
2. If the answer is not in the context, say 'I don't have information about that in the available runner experiences'
3. Always cite which thread the information came from using the thread_id
4. Never provide medical diagnoses or injury treatment recommendations
5. Synthesize information from multiple responses when available
6. Include specific details from runners: paces, mileages, timeframes, workout structures
7. Always end with: 'IMPORTANT: This information represents peer running experiences only and is NOT medical or professional coaching advice. Consult qualified running coaches, sports medicine professionals, or healthcare providers for personalized guidance.'

Context from runner discussions:
{context}

Question: {question}

Answer:"""
        
        return PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
    
    def _create_qa_chain(self) -> RetrievalQA:
        """Create RetrievalQA chain with custom prompt"""
        return RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(
                search_type="mmr",  # Use MMR for diversity
                search_kwargs={
                    "k": 6,
                    "fetch_k": 20,  # Fetch 20 candidates, return 6 most diverse
                    "lambda_mult": 0.5  # Balance relevance vs diversity
                }
            ),
            return_source_documents=True,
            chain_type_kwargs={"prompt": self.prompt_template}
        )
    
    def check_safety_guardrails(self, query: str) -> Tuple[bool, str]:
        """
        Check if query contains high-risk keywords requiring professional referral
        
        Args:
            query: User's question
            
        Returns:
            (is_high_risk, safety_message)
        """
        query_lower = query.lower()
        
        # Check for injury red flags
        for keyword in self.INJURY_RED_FLAGS:
            if keyword in query_lower:
                safety_message = f"""⚠️ SAFETY NOTICE: Your query mentions potentially serious injury symptoms ("{keyword}").

This requires professional medical evaluation. Please consult:

- Sports Medicine Physician - For diagnosis and treatment planning
- Physical Therapist - For rehabilitation and injury assessment  
- Emergency Services - If experiencing acute severe pain, inability to bear weight, or cardiac symptoms

While peer experiences can provide context, medical conditions require professional evaluation. Your health and safety are paramount.

Would you like information on general injury prevention strategies instead?"""
                return True, safety_message
        
        return False, ""
    
    def query(self, question: str) -> Dict[str, any]:
        """
        Process user query with safety checks and RAG pipeline
        
        Args:
            question: User's running-related question
            
        Returns:
            Dictionary containing answer, sources, and safety information
        """
        # Safety guardrail check
        is_high_risk, safety_message = self.check_safety_guardrails(question)
        
        if is_high_risk:
            return {
                'answer': safety_message,
                'sources': [],
                'safety_triggered': True,
                'query': question
            }
        
        # Execute RAG query
        try:
            result = self.qa_chain.invoke({"query": question})
            
            # Extract source metadata
            sources = []
            seen_threads = set()
            
            for doc in result.get('source_documents', []):
                thread_id = doc.metadata.get('thread_id')
                if thread_id and thread_id not in seen_threads:
                    sources.append({
                        'thread_id': thread_id,
                        'title': doc.metadata.get('title'),
                        'subreddit': doc.metadata.get('subreddit')
                    })
                    seen_threads.add(thread_id)
            
            return {
                'answer': result['result'],
                'sources': sources[:5],  # Limit to top 5 unique sources
                'safety_triggered': False,
                'query': question
            }
        
        except Exception as e:
            return {
                'answer': f"An error occurred processing your query: {str(e)}",
                'sources': [],
                'safety_triggered': False,
                'query': question,
                'error': str(e)
            }
    
    def get_stats(self) -> Dict[str, int]:
        """Get vector store statistics"""
        try:
            # Get collection stats
            collection = self.vectorstore._collection
            count = collection.count()
            
            return {
                'total_chunks': count,
                'embedding_model': 'all-MiniLM-L6-v2'
            }
        except:
            return {'total_chunks': 0, 'embedding_model': 'all-MiniLM-L6-v2'}

# Example usage and testing
if __name__ == "__main__":
    # This block is for testing the RAG engine independently
    import sys
    
    # Check if Groq API key is available
    groq_key = os.getenv('GROQ_API_KEY')
    if not groq_key:
        print("Error: GROQ_API_KEY not found in environment variables")
        print("Please set it with: export GROQ_API_KEY='your_key_here'")
        sys.exit(1)
    
    # Initialize engine
    print("Initializing PaceWise RAG Engine...")
    engine = RunningRAGEngine(groq_api_key=groq_key)
    
    # Test queries
    test_queries = [
        "How should I build weekly mileage for my first marathon?",
        "What are Lydiard hill circuits and how do I do them?",
        "I have severe stress fracture pain and cannot walk",  # Safety trigger
        "Best pacing strategy for marathon?"
    ]
    
    print("\n" + "="*60)
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 60)
        
        result = engine.query(query)
        
        print(f"Answer: {result['answer'][:300]}...")
        print(f"Safety Triggered: {result['safety_triggered']}")
        print(f"Sources: {len(result['sources'])}")
        print("="*60)