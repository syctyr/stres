import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time
import random

# --- CONFIGURATION & STYLING ---
st.set_page_config(page_title="The Deterministic Life Auditor", layout="wide", page_icon="💀")

# CSS to make it look "Cyberpunk/Terminal" style
st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
        color: #00ff41;
    }
    .stButton>button {
        color: #0e1117;
        background-color: #00ff41;
        border: none;
        font-weight: bold;
    }
    h1, h2, h3 {
        font-family: 'Courier New', Courier, monospace;
    }
</style>
""", unsafe_allow_html=True)

# --- COMPLEX LOGIC CLASSES ---

class ActuarialEngine:
    def __init__(self, age, gender, habits):
        self.age = age
        self.gender = gender
        self.habits = habits # dictionary of bad habits
        self.base_expectancy = 82 if gender == 'Female' else 76
        
    def calculate_deadline(self):
        modifier = 0
        if self.habits['smoker']: modifier -= 10
        if self.habits['sedentary']: modifier -= 5
        if self.habits['stress_level'] > 7: modifier -= 4
        if self.habits['hours_social_media'] > 4: modifier -= 2 # Brain rot penalty
        
        final_age = self.base_expectancy + modifier
        years_left = max(0, final_age - self.age)
        days_left = years_left * 365
        return final_age, int(days_left)

class FinancialDoomSimulator:
    def __init__(self, savings, monthly_burn, inflation_rate=0.03):
        self.savings = savings
        self.burn = monthly_burn
        self.inflation = inflation_rate

    def run_monte_carlo(self, years=30, simulations=100):
        # Generates 100 possible economic futures
        results = []
        for _ in range(simulations):
            path = [self.savings]
            current_money = self.savings
            for m in range(years * 12):
                market_return = np.random.normal(0.005, 0.04) # Volatile market
                current_money = current_money * (1 + market_return) - (self.burn * (1 + self.inflation)**(m/12))
                path.append(max(0, current_money))
            results.append(path)
        return np.array(results)

# --- MAIN APP UI ---

st.title("💀 The Deterministic Life Auditor")
st.markdown("### `System Status: JUDGING USER...`")

with st.sidebar:
    st.header("Input Your Parameters")
    age = st.slider("Current Age", 18, 90, 30)
    gender = st.selectbox("Biological Sex (Actuarial Standard)", ["Male", "Female"])
    savings = st.number_input("Total Liquid Savings ($)", value=5000)
    monthly_spend = st.number_input("Monthly Burn Rate ($)", value=3000)
    
    st.subheader("Vices & Flaws")
    smoker = st.checkbox("Smoker?")
    sedentary = st.checkbox("Sedentary Lifestyle? (Be honest)")
    social_media = st.slider("Hours/Day on Social Media", 0, 16, 4)
    stress = st.slider("Stress Level (1-10)", 1, 10, 6)
    
    run_audit = st.button("INITIATE JUDGMENT")

if run_audit:
    # 1. PROCESSING ANIMATION
    progress_bar = st.progress(0)
    status_text = st.empty()
    for i in range(100):
        time.sleep(0.01)
        if i == 20: status_text.text("Accessing Bank Records (Simulated)...")
        if i == 50: status_text.text("Analyzing Wasted Potential...")
        if i == 80: status_text.text("Calculating Regret Index...")
        progress_bar.progress(i + 1)
    status_text.text("AUDIT COMPLETE.")

    # 2. THE ACTUARIAL MATH
    engine = ActuarialEngine(age, gender, {
        'smoker': smoker, 
        'sedentary': sedentary, 
        'hours_social_media': social_media,
        'stress_level': stress
    })
    death_age, days_left = engine.calculate_deadline()
    
    # 3. THE FINANCIAL MATH
    fin_sim = FinancialDoomSimulator(savings, monthly_spend)
    sim_data = fin_sim.run_monte_carlo()
    bankruptcy_prob = np.mean([1 if path[-1] == 0 else 0 for path in sim_data]) * 100

    # --- THE DASHBOARD OF PAIN ---
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Estimated Death Age", value=f"{death_age} Years")
        st.metric(label="Days Remaining", value=f"{days_left:,}", delta="-1 (Today)", delta_color="inverse")
    
    with col2:
        mediocrity_score = 100 - (savings / (age * 1000)) * 10 # Arbitrary cruel math
        st.metric(label="Mediocrity Index", value=f"{min(99.9, max(0, mediocrity_score)):.1f}%")
        st.caption("Percentile of people doing better than you.")
        
    with col3:
        st.metric(label="Probability of Ruin", value=f"{bankruptcy_prob:.1f}%")
        if bankruptcy_prob > 50:
            st.error("FINANCIAL COLLAPSE IMMINENT")
        else:
            st.warning("SURVIVAL UNLIKELY")

    # --- VISUALIZATION ---
    st.markdown("---")
    st.subheader("📉 The Slope of Your Decline")
    
    # Financial Chart
    fig = go.Figure()
    for i in range(min(10, len(sim_data))): # Show first 10 simulations
        fig.add_trace(go.Scatter(y=sim_data[i], mode='lines', line=dict(width=1), name=f'Reality #{i+1}'))
    
    fig.update_layout(
        title="100 Simulated Economic Futures (Monte Carlo)",
        xaxis_title="Months from Now",
        yaxis_title="Net Worth ($)",
        template="plotly_dark",
        showlegend=False
    )
    st.plotly_chart(fig, use_container_width=True)

    # --- THE VERDICT (TEXT GENERATION) ---
    st.markdown("---")
    st.subheader("📝 Final Verdict (Generated by STRES Logic)")
    
    verdict_text = ""
    if social_media > 3:
        verdict_text += f"You spend {social_media} hours a day scrolling. That is {social_media * 365} hours a year. In the time you wasted watching other people live, you could have learned a language or built a business. "
    
    if savings < monthly_spend * 3:
        verdict_text += "Your financial runway is shorter than your attention span. One bad month and you are effectively homeless. "
    
    if death_age < 75:
        verdict_text += "Biology is failing you. Your habits are writing checks your organs can't cash. "

    st.warning(f"AI ANALYSIS: {verdict_text} Conclusion: You are effectively an NPC (Non-Player Character) in your own life.")

else:
    st.info("Waiting for input data... Do not be afraid of the truth.")