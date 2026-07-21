import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# Page config
st.set_page_page_config(
    page_title="QuoteIQ Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 QuoteIQ Insurance Analytics Platform")
st.markdown("---")

# Create two columns
col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("📝 Enter Quote Details")
    
    with st.form("quote_form"):
        # Basic Info
        quote_id = st.text_input("Quote ID", "Q1001")
        
        col_age, col_exp = st.columns(2)
        with col_age:
            driver_age = st.number_input("Driver Age", 18, 100, 30)
        with col_exp:
            driving_exp = st.number_input("Experience (yrs)", 0, 80, 5)
        
        col_acc, col_cit = st.columns(2)
        with col_acc:
            accidents = st.number_input("Accidents", 0, 10, 0)
        with col_cit:
            citations = st.number_input("Citations", 0, 10, 0)
        
        # Vehicle & Salary
        col_veh, col_sal = st.columns(2)
        with col_veh:
            vehicle_cost = st.number_input("Vehicle Cost ($)", 0, 100000, 25000)
        with col_sal:
            salary = st.number_input("Salary ($)", 0, 500000, 85000)
        
        # Selections
        coverage = st.selectbox("Coverage Type", ["Liability", "Comprehensive", "Collision"])
        agent_type = st.selectbox("Agent Type", ["EA", "Broker", "Direct"])
        region = st.selectbox("Region", ["North", "South", "East", "West"])
        
        # Premium
        col_prem, col_valid = st.columns(2)
        with col_prem:
            quoted_premium = st.number_input("Quoted Premium ($)", 0, 5000, 700)
        with col_valid:
            valid_days = st.number_input("Valid Days", 1, 60, 15)
        
        submitted = st.form_submit_button("🚀 Analyze Quote", use_container_width=True)

# API endpoint
API_URL = "http://127.0.0.1:8000/analyze"

if submitted:
    with st.spinner("🤖 Agents are analyzing your quote..."):
        # Prepare data for API
        quote_data = {
            "quote_id": quote_id,
            "HH_Vehicles": 1,
            "HH_Drivers": 1,
            "Driver_Age": driver_age,
            "Driving_Exp": driving_exp,
            "Prev_Accidents": accidents,
            "Prev_Citations": citations,
            "Annual_Miles_Mid": 12000,
            "Vehicle_Cost_Mid": vehicle_cost,
            "Salary_Mid": salary,
            "Coverage": coverage,
            "Agent_Type": agent_type,
            "Region": region,
            "Sal_Range": "80-120k",
            "Re_Quote": 0,
            "Quoted_Premium": quoted_premium,
            "Q_Valid_DT": valid_days
        }
        
        try:
            # Call your API
            response = requests.post(API_URL, json=quote_data)
            result = response.json()
            
            # Store results
            st.session_state['result'] = result
            st.session_state['quote_data'] = quote_data
            st.success("✅ Analysis complete!")
            
        except Exception as e:
            st.error(f"❌ Error: {e}")
            st.info("Make sure your FastAPI server is running: python -m uvicorn api.main:app --reload")

# Display results
if 'result' in st.session_state:
    result = st.session_state['result']
    quote_data = st.session_state['quote_data']
    
    with col2:
        # Header
        st.subheader(f"📄 QUOTE REF #{result['quote_id']}")
        st.caption(f"Analyzed: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        
        # Agent 1 - Risk Profile
        with st.container():
            st.markdown("### 🎯 Agent 1: Risk Assessment")
            agent1 = result['agent_outputs']['agent1']
            
            risk_col1, risk_col2 = st.columns(2)
            with risk_col1:
                risk_tier = agent1['risk_tier_name']
                risk_color = "🟢" if risk_tier == "Low" else "🟡" if risk_tier == "Medium" else "🔴"
                st.metric("Risk Tier", f"{risk_color} {risk_tier}")
            
            with risk_col2:
                st.metric("Risk Probability", f"{agent1['risk_probability']*100:.0f}%")
            
            st.caption(agent1['explanation'])
        
        st.divider()
        
        # Agent 2 - Conversion Predictor
        with st.container():
            st.markdown("### 📈 Agent 2: Conversion Predictor")
            agent2 = result['agent_outputs']['agent2']
            
            conv_col1, conv_col2, conv_col3 = st.columns(3)
            with conv_col1:
                st.metric("Conversion Probability", f"{agent2['conversion_probability']:.1f}%")
            with conv_col2:
                st.metric("Confidence", f"{agent2['confidence_score']:.1f}%")
            with conv_col3:
                status = "📞 Agent" if agent2.get('needs_escalation') else "✅ Auto"
                st.metric("Routing", agent2['routing_decision'])
            
            if agent2.get('needs_escalation'):
                st.warning(f"⚠️ {agent2.get('escalation_reason', 'Agent review needed')}")
            st.caption(agent2['explanation'])
        
        st.divider()
        
        # Agent 4 - Decision
        with st.container():
            st.markdown("### 🤖 Agent 4: Final Decision")
            agent4 = result['agent_outputs']['agent4']
            
            decision_col1, decision_col2 = st.columns(2)
            with decision_col1:
                action = agent4['action'].replace('_', ' ').title()
                st.success(f"**Action:** {action}")
            
            with decision_col2:
                final_premium = agent4.get('final_premium', quote_data['Quoted_Premium'])
                st.metric("Final Premium", f"${final_premium:.2f}", 
                         delta=f"${final_premium - quote_data['Quoted_Premium']:.2f}")
        
        st.divider()
        
        # Quote Summary
        with st.container():
            st.markdown("### 📋 Quote Summary")
            
            # Create a nice grid of info
            info_cols = st.columns(4)
            info_data = [
                ("Driver Age", quote_data['Driver_Age']),
                ("Experience", f"{quote_data['Driving_Exp']} yrs"),
                ("Accidents", quote_data['Prev_Accidents']),
                ("Citations", quote_data['Prev_Citations']),
                ("Coverage", quote_data['Coverage']),
                ("Region", quote_data['Region']),
                ("Agent", quote_data['Agent_Type']),
                ("Valid Until", (datetime.now() + pd.Timedelta(days=valid_days)).strftime('%b %d, %Y'))
            ]
            
            for i, (label, value) in enumerate(info_data):
                with info_cols[i % 4]:
                    st.markdown(f"**{label}**")
                    st.markdown(f"{value}")