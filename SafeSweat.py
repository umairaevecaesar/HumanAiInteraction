import streamlit as st
import time
import random

# --- APP CONFIGURATION ---
st.set_page_config(
    page_title="SafeSweat Pro - Bio-Adaptive Fitness",
    page_icon="🛡️",
    layout="wide"  # Wide layout looks more professional
)

# --- STYLING ---
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        border-radius: 8px;
    }
    .exercise-card {
        padding: 15px;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin-bottom: 10px;
        border-left: 5px solid #4CAF50;
    }
    .risk-card {
        border-left: 5px solid #FF5252;
        background-color: #ffebee;
    }
</style>
""", unsafe_allow_html=True)

# --- MOCK DATA & LOGIC ---
def analyze_biomechanics(focus_area, injury, intensity):
    """
    Simulates a complex AI analysis process.
    """
    # Simulate processing steps for "Wow" effect
    with st.status("🧬 AI Analysis in progress...", expanded=True) as status:
        st.write("Loading musculoskeletal model...")
        time.sleep(0.8)
        st.write(f"Simulating force vectors on {injury}...")
        time.sleep(0.8)
        st.write(f"Optimizing for {intensity} intensity...")
        time.sleep(0.5)
        status.update(label="✅ Routine Generated!", state="complete", expanded=False)
    
    # Logic Database
    exercises = [
        # (Name, Type, Risk Factor, Benefit)
        ("Barbell Squat", "Legs", "Knee", "High hypertrophy"),
        ("Box Jumps", "Legs", "Knee", "Explosive power"),
        ("Wall Sits", "Legs", "None", "Isometric endurance"),
        ("Glute Bridges", "Legs", "None", "Posterior chain isolation"),
        ("Overhead Press", "Shoulders", "Shoulder", "Upper body strength"),
        ("Lateral Raises", "Shoulders", "None", "Deltoid isolation"),
        ("Deadlift", "Back", "Lower Back", "Full body compound"),
        ("Bird-Dogs", "Core", "None", "Spinal stability"),
        ("Floor Press", "Chest", "Shoulder", "Reduced range of motion"),
    ]

    routine = []
    impact_score = 0
    
    # Filtering Logic
    for name, target, risk, benefit in exercises:
        # Basic filtering by focus area (mock)
        if focus_area == "Leg Day" and target != "Legs": continue
        if focus_area == "Push Day" and target not in ["Chest", "Shoulders"]: continue

        # Injury Adaptation Logic
        if injury == risk:
            # SWAP logic
            if name == "Barbell Squat":
                routine.append({
                    "name": "Wall Sits with Hold",
                    "sets": "3 sets x 60s",
                    "reason": "Replaced Squat: Reduces shear force on the knee joint.",
                    "tag": "Safe Swap 🛡️"
                })
                impact_score += 10
            elif name == "Overhead Press":
                routine.append({
                    "name": "Lateral Raises (Light)",
                    "sets": "3 sets x 15 reps",
                    "reason": "Replaced OHP: Avoids subacromial impingement.",
                    "tag": "Safe Swap 🛡️"
                })
                impact_score += 10
            elif name == "Deadlift":
                routine.append({
                    "name": "Bird-Dogs",
                    "sets": "3 sets x 10 reps",
                    "reason": "Replaced Deadlift: Zero spinal compression load.",
                    "tag": "Rehab Focus 🏥"
                })
                impact_score += 5
        else:
            # Standard Logic
            routine.append({
                "name": name,
                "sets": "3 sets x 8-12 reps",
                "reason": f"Standard effective movement for {benefit}.",
                "tag": "Standard 🔥"
            })
            impact_score += 25

    # Adjust based on intensity slider
    if intensity == "Rehab Mode (Low)":
        routine = [r for r in routine if "Standard" not in r['tag']] # Filter out heavy stuff
        impact_score = max(10, impact_score // 2)
    
    return routine, impact_score

# --- UI LAYOUT ---

# Sidebar: Context (HAX G4)
with st.sidebar:
    st.header("👤 User Bio-Profile")
    focus = st.selectbox("Target Muscle Group", ["Leg Day", "Push Day", "Full Body"])
    injury = st.selectbox("Active Injury Constraint", ["None", "Knee", "Shoulder", "Lower Back"])
    
    st.divider()
    
    st.subheader("⚙️ System Parameters")
    intensity = st.select_slider("Intensity Level", options=["Rehab Mode (Low)", "Maintenance", "Hypertrophy (High)"])
    
    st.info("ℹ️ **Context Awareness:** The AI adjusts volume and selection based on your specific injury constraint.")

# Main Page
st.title("🛡️ SafeSweat Pro")
st.caption("Bio-Adaptive Workout Generator powered by LLM")

# HAX G2: Uncertainty/Safety Disclaimer
st.warning("⚠️ **Medical Safety Guardrail:** This system provides biomechanical suggestions, not medical advice. If you experience sharp pain, terminate the session immediately.")

# Input Section
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(f"**Goal:** Generate a safe **{focus}** routine while protecting the **{injury}**.")
with col2:
    generate_btn = st.button("🚀 Generate Protocol", type="primary")

# Output Section
if generate_btn:
    routine, score = analyze_biomechanics(focus, injury, intensity)
    
    # Visual Metrics (The "Wow" Factor)
    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Projected Joint Impact", f"{score}/100", delta="-Low Risk" if score < 40 else "Moderate", delta_color="inverse")
    m2.metric("Exercises Generated", len(routine))
    m3.metric("Safety Confidence", "94%", delta="High")

    st.subheader("📋 Prescribed Protocol")
    
    # Display Cards
    for i, ex in enumerate(routine):
        with st.container():
            # HAX G11: Explainability embedded in the card
            c1, c2 = st.columns([3, 1])
            with c1:
                st.markdown(f"### {i+1}. {ex['name']}")
                st.caption(ex['sets'])
                if "Safe Swap" in ex['tag']:
                    st.success(f"**AI Adjustment:** {ex['reason']}") # Highlights the "Intelligence"
                else:
                    st.markdown(f"*{ex['reason']}*")
            with c2:
                st.markdown(f"**{ex['tag']}**")
                # HAX G9: Efficient Correction
                if st.button("🔄 Swap", key=f"swap_{i}"):
                    st.toast("AI: Searching for alternatives...", icon="🤖")
            st.divider()

    # HAX G9 & G15: Global Controls & Feedback
    st.markdown("#### Session Controls")
    c1, c2 = st.columns(2)
    with c1:
        st.button("💾 Export to Calendar")
    with c2:
        st.button("👎 Report Unsafe Suggestion")