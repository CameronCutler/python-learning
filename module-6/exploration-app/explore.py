import streamlit as st

st.title("Trip Planning Explorer")
st.write("Build a trip plan and calculate an estimated cost using the controls below.")

st.header("Your Trip Details")

name = st.text_input("Traveler name", placeholder="Enter your name")
destination = st.selectbox(
    "Destination",
    ["New York", "San Francisco", "Chicago", "Seattle"],
)
travelers = st.number_input("Number of travelers", min_value=1, max_value=10, value=1)
days = st.slider("Trip length (days)", min_value=1, max_value=14, value=3)
travel_date = st.date_input("Departure date")
activities = st.multiselect(
    "Activities",
    ["Museum", "Food tour", "Concert", "Hiking", "City tour"],
)
travel_class = st.radio("Travel class", ["Economy", "Comfort", "Luxury"])
include_insurance = st.checkbox("Add travel insurance")

base_rates = {
    "New York": 220,
    "San Francisco": 260,
    "Chicago": 190,
    "Seattle": 210,
}
class_multipliers = {"Economy": 1.0, "Comfort": 1.35, "Luxury": 1.75}
activity_cost = len(activities) * 75
lodging = base_rates[destination] * days * travelers
travel = base_rates[destination] * 0.5 * travelers * class_multipliers[travel_class]
insurance = 45 * travelers if include_insurance else 0
total = lodging + travel + activity_cost + insurance

st.header("Trip Summary")

greeting = name.strip() if name.strip() else "Traveler"
st.write(f"Hello, **{greeting}**! Here is your {destination} plan.")
st.metric("Estimated Total", f"${total:,.2f}")
st.info(f"{travelers} traveler(s) · {days} day(s) · Departing {travel_date}")

st.subheader("Cost Breakdown")
st.write(f"**Lodging:** ${lodging:,.2f}")
st.write(f"**Travel:** ${travel:,.2f}")
st.write(f"**Activities:** ${activity_cost:,.2f}")

if include_insurance:
    st.success("Travel insurance is included in the estimate.")
else:
    st.warning("Travel insurance is not included.")

if travel_class == "Luxury":
    st.warning("You selected the premium luxury travel experience.")
elif travel_class == "Comfort":
    st.info("Comfort includes a balance of convenience and cost.")
else:
    st.success("Economy is the most budget-friendly travel option.")

if activities:
    st.subheader("Selected Activities")
    st.write(", ".join(activities))
else:
    st.write("No activities selected yet.")

progress = min((days / 14) * 100, 100)
st.subheader("Trip Length")
st.progress(int(progress), text=f"{days} of 14 maximum days")