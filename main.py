import streamlit as st
import locale

# --- Page Configuration ---
st.set_page_config(
    page_title="SIP Calculator",
    page_icon="💰",
    layout="centered"
)

# --- Backend Logic Functions ---
def sip_calc(p, r, t):
    """Calculates the future value of an SIP."""
    try:
        i = (r / 100) / 12  # Monthly rate
        n = t * 12          # Number of months
        # Future value formula for annuity due
        m = p * (((1 + i)**n - 1) / i) * (1 + i)
        return m
    except ZeroDivisionError:
        return p * n

def find_sip(gain, r, t):
    """Calculates the monthly SIP needed to achieve a desired wealth gain."""
    try:
        i = (r / 100) / 12  # Monthly rate
        n = t * 12          # Number of months
        # Future value factor for a series of ₹1 investments
        fv_factor = (((1 + i)**n - 1) / i) * (1 + i)
        # Handle the case where the return is zero or negative
        if (fv_factor - n) <= 0:
            return float('inf') # Indicates an impossible goal
        # Rearranged formula to solve for p
        p = gain / (fv_factor - n)
        return p
    except ZeroDivisionError:
         return float('inf')


# --- Streamlit UI ---
st.title("💰 SIP Calculator")
st.write("A tool to calculate the future value of your investments or the SIP required to meet your financial goals.")

# --- Mode Selection ---
mode = st.sidebar.radio(
    "Select Calculator Mode",
    ("Future Value Calculator", "Goal Calculator"),
    captions=["Calculate wealth growth", "Find required monthly SIP"]
)

st.sidebar.markdown("---")
st.sidebar.write("Built with ❤️ using Streamlit")


# --- MODE 1: FUTURE VALUE CALCULATOR ---
if mode == "Future Value Calculator":
    st.header("Future Value Calculator")

    # --- User Inputs ---
    p = st.number_input("Monthly Investment (₹)", min_value=500, value=5000, step=500, help="Amount you plan to invest every month.")
    r = st.slider("Expected Annual Return (%)", 1.0, 30.0, 12.0, 0.5, help="The estimated annual growth rate of your investment.")
    t = st.slider("Investment Tenure (Years)", 1, 40, 10, help="The total duration of your investment.")

    # --- Calculation ---
    n = t * 12
    m = sip_calc(p, r, t)
    inv = p * n
    gain = m - inv

    # --- Display Results ---
    st.markdown("---")
    st.subheader("📊 Investment Results")

    col1, col2, col3 = st.columns(3)
    col1.metric(label="Total Invested", value=f"₹ {inv:,.0f}")
    col2.metric(label="Wealth Gained", value=f"₹ {gain:,.0f}")
    col3.metric(label="Future Value", value=f"₹ {m:,.0f}")

# --- MODE 2: GOAL CALCULATOR ---
elif mode == "Goal Calculator":
    st.header("Goal Calculator")

    # --- User Inputs ---
    gain = st.number_input("Desired Wealth Gain (₹)", min_value=10000, value=1000000, step=25000, help="The amount of profit you want to earn over the tenure.")
    r = st.slider("Expected Annual Return (%)", 1.0, 30.0, 12.0, 0.5, help="The estimated annual growth rate of your investment.")
    t = st.slider("Investment Tenure (Years)", 1, 40, 10, help="The duration in which you want to achieve your goal.")

    # --- Calculation ---
    p_needed = find_sip(gain, r, t)

    # --- Display Results ---
    st.markdown("---")
    st.subheader("🎯 Required Monthly Investment")

    if p_needed == float('inf'):
        st.error("This goal is not achievable with the given return rate and tenure. Please increase tenure or expected return.")
    else:
        st.metric(
            label=f"To gain ₹{gain:,.0f} in {t} years at {r}% return, you need a monthly SIP of:",
            value=f"₹ {p_needed:,.0f}"
        )

        # --- Verification Section ---
        with st.expander("Show Verification Details"):
            inv_total = p_needed * t * 12
            m_final = inv_total + gain
            st.write(f"Investing this amount will result in:")
            st.write(f"- **Total Investment:** ₹{inv_total:,.0f}")
            st.write(f"- **Final Maturity Value:** ₹{m_final:,.0f}")
