import streamlit as st

# Page configuration
st.set_page_config(page_title="Ultimate Health Tracker", page_icon="🏋️‍♂️", layout="centered")

st.title("🏋️‍♂️ Personal Health & Nutrition Tracker")
st.write("Welcome! Apne fitness goals, daily protein aur paani ka log yahan maintain karein.")

st.markdown("---")
st.header("1. Personal Details")

# Input widgets
weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=75.0, step=0.5)
height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=180.0, step=0.5)
age = st.number_input("Age (years)", min_value=10, max_value=100, value=22, step=1)

# BMR & TDEE Calculations
bmr = 10 * weight + 6.25 * height - 5 * age + 5
tdee = bmr * 1.55  # Moderately active multiplier

st.info(f"🔥 Aapka Base BMR: {round(bmr)} Calories")

st.markdown("---")
st.header("🎯 Fitness Goal")
goal = st.selectbox("Apna Goal Choose Karein:", ["Mass Gain / Muscle Building", "Weight Maintenance", "Fat Loss / Cutting"])

# Goals logical framework
if goal == "Mass Gain / Muscle Building":
    target_cal = tdee + 350  
    protein_target = weight * 2.0  # Bodybuilding standard: 2g per kg
elif goal == "Weight Maintenance":
    target_cal = tdee
    protein_target = weight * 1.6
else:
    target_cal = tdee - 400
    protein_target = weight * 2.2

# Dashboard Results
st.subheader("📊 Daily Target Dashboard")
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Target Calories", value=f"{round(target_cal)} kcal/day")
with col2:
    st.metric(label="Target Protein (Min)", value=f"{round(protein_target)} grams/day")

st.markdown("---")
st.header("🥛 Daily Food & Protein Tracker")

# Multi-food tracking system
col_f1, col_f2 = st.columns(2)
with col_f1:
    soya_paneer = st.slider("Soya Paneer (grams):", min_value=0, max_value=500, value=100, step=50)
    normal_paneer = st.slider("Normal Dairy Paneer (grams):", min_value=0, max_value=500, value=0, step=50)
with col_f2:
    eggs = st.number_input("Whole Eggs (Count):", min_value=0, max_value=12, value=0, step=1)
    oats = st.slider("Oats (grams):", min_value=0, max_value=200, value=0, step=20)
    milk = st.slider("Milk (ml):", min_value=0, max_value=1000, value=0, step=100)

# Protein calculation logic
p_soya = (soya_paneer / 100) * 14
p_normal = (normal_paneer / 100) * 18  
p_eggs = eggs * 6
p_oats = (oats / 100) * 11
p_milk = (milk / 100) * 3.3
total_protein_consumed = p_soya + p_normal + p_eggs + p_oats + p_milk

st.success(f"💪 Total Protein Consumed Today: {round(total_protein_consumed, 1)}g / {round(protein_target)}g")
progress_percentage = min(total_protein_consumed / protein_target, 1.0)
st.progress(progress_percentage)

# NEW FEATURE: Desi Diet Plan Generator
st.markdown("---")
st.header("🥗 Quick Desi Diet Suggestion")
if st.button("Generate Diet Plan Based on Goal"):
    st.subheader(f"📋 Your Custom {goal} Diet Setup:")
    if goal == "Mass Gain / Muscle Building":
        st.write("- **Breakfast:** 60-80g Oats + 250ml Milk + Banana / Dates.")
        st.write("- **Post-Workout:** 3-5g Creatine + 3-4 Whole Eggs.")
        st.write("- **Lunch/Dinner:** 100-150g Paneer (Normal/Soya) + Rice/Roti + Dal.")
        st.write("- **Snack:** Handful of Peanuts/Almonds.")
    elif goal == "Weight Maintenance":
        st.write("- **Breakfast:** 50g Oats with Milk or 3 Egg Whites Toast.")
        st.write("- **Lunch/Dinner:** Normal Ghar ka khana + 100g Paneer or 150g Dahi.")
        st.write("- **Snack:** Roasted Chana + Green Tea.")
    else:
        st.write("- **Breakfast:** 4 Egg Whites + 1 Whole Egg Veggie Omelette.")
        st.write("- **Lunch/Dinner:** 150g Soya Paneer (Tofu) / Lean Protein + Big Bowl of Salad.")
        st.write("- **Snack:** Sprouts Chat / Black Coffee.")

# NEW FEATURE: Water Intake Tracker
st.markdown("---")
st.header("💧 Daily Water Intake Tracker")
water_liters = st.number_input("Aaj kitna paani piya? (in Liters):", min_value=0.0, max_value=10.0, value=2.0, step=0.5)

if water_liters < 3.5:
    st.warning("⚠️ High protein diet par hydration zaroori hai! Kam se kam 3.5 - 4 Liters paani ka target rakhein.")
else:
    st.success("💧 Perfect! Optimum hydration levels maintained. Creatine aur recovery ke liye ekdum sahi hai.")

st.markdown("---")
st.header("🔋 Supplement Log")

# Creatine tracking
creatine_taken = st.checkbox("Kya aapne aaj Creatine (3g-5g) li hai?")
if creatine_taken:
    st.balloons()
    st.success("✅ Great job! Muscle hydration aur strength ke liye daily consistency zaroori hai.")
else:
    st.warning("⚠️ Reminder: Agar aaj ki dose miss hui hai, toh workout ke aas-paas complete kar lein!")