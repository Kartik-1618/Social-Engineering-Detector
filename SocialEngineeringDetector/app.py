import streamlit as st
from detector import analyze_message
from sample_messages import SAMPLE_MESSAGES

st.set_page_config(
    page_title="AI Social Engineering Detector",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS for the UI
st.markdown("""
<style>
    .stTextArea textarea {
        font-size: 16px !important;
    }
    .risk-high {
        color: #ff4b4b;
        font-weight: bold;
    }
    .risk-medium {
        color: #ffa421;
        font-weight: bold;
    }
    .risk-low {
        color: #21c354;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ AI Social Engineering Detector")
st.markdown("""
**Offline Rule-Based Expert System**  
Analyze any text message, email, chat, or social media post for signs of Social Engineering. 
This project uses Knowledge Representation, Logical Inference, and Forward Chaining to detect scams accurately.
""")

st.divider()

# Input Section
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Message Analyzer")
    
    # Sample selection
    sample_choice = st.selectbox("Load a sample message (Optional):", list(SAMPLE_MESSAGES.keys()))
    
    # Text Input
    default_text = SAMPLE_MESSAGES[sample_choice] if sample_choice != "Select a message..." else ""
    
    # user_input
    user_input = st.text_area(
        "Paste the message, chat, or email content here:", 
        value=default_text,
        height=150,
        placeholder="E.g., URGENT: Your account has been compromised. Click here to verify your identity."
    )
    
    # Buttons
    btn_col1, btn_col2 = st.columns([1, 4])
    with btn_col1:
        analyze_btn = st.button("🔍 Analyze Message", type="primary")
    with btn_col2:
        clear_btn = st.button("🗑️ Clear")
        if clear_btn:
            pass # Streamlit handles reload nicely for basic inputs

# Analysis Section
if analyze_btn and user_input:
    with st.spinner("Analyzing message through Expert System..."):
        results = analyze_message(user_input)
        
    st.divider()
    
    res_col1, res_col2 = st.columns([1, 1])
    
    with res_col1:
        st.subheader("Analysis Results")
        
        # Determine color based on risk
        risk_color = "risk-low"
        if results["score"] > 30:
            risk_color = "risk-medium"
        if results["score"] > 55:
            risk_color = "risk-high"
            
        st.markdown(f"### Prediction: <span class='{risk_color}'>{results['prediction']}</span>", unsafe_allow_html=True)
        st.markdown(f"**Risk Score:** {results['score']}%")
        st.markdown(f"**Risk Level:** {results['risk_level']}")
        st.markdown(f"**Attack Type:** {results['attack_type']}")
        
        st.markdown("### 🎯 Recommendations")
        for rec in results['recommendations']:
            st.info(rec)
            
    with res_col2:
        st.subheader("Reasoning Engine (Forward Chaining)")
        
        with st.expander("🔍 Detected Indicators (Extracted Facts)", expanded=True):
            if results["detected_indicators"]:
                for ind in results["detected_indicators"]:
                    st.write(f"✓ {ind}")
            else:
                st.write("No suspicious indicators found.")
                
        with st.expander("⚡ Triggered Rules (Inference)", expanded=True):
            if results["triggered_rules"]:
                for rule in results["triggered_rules"]:
                    st.write(f"- {rule}")
            else:
                st.write("No specific rules triggered.")
                
        with st.expander("⚙️ NLP Preprocessing Debug", expanded=False):
            st.json({
                "Normalized": results["preprocessed_info"]["normalized"],
                "Tokens": list(results["preprocessed_info"]["tokens"]),
                "Has URL": results["preprocessed_info"]["has_url"],
                "Has Email": results["preprocessed_info"]["has_email"]
            })
