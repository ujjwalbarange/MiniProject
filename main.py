import streamlit as st
import locale

#Page Configuration
st.set_page_config(
    page_title="SIP Calculator",
    page_icon="💰",
    layout="centered"
)

#Backend Logic Functions
def sip_calc(p, r, t):
    try:
        i = (r / 100) / 12  # Monthly rate
        n = t * 12          # Number of months
        m = p * (((1 + i)**n - 1) / i) * (1 + i)
        return m
    except ZeroDivisionError:
        return p * n

def find_sip(gain, r, t):
    try:
        i = (r / 100) / 12  # Monthly rate
        n = t * 12          # Number of months
        fv_factor = (((1 + i)**n - 1) / i) * (1 + i)
        if (fv_factor - n) <= 0:
            return float('inf') # Indicates an impossible goal
        # Rearranged formula to solve for p
        p = gain / (fv_factor - n)
        return p
    except ZeroDivisionError:
         return float('inf')


st.title("💰 SIP Calculator")
st.write("A tool to calculate the future value of your investments or the SIP required to meet your financial goals.")

mode = st.sidebar.radio(
    "Select Calculator Mode",
    ("Future Value Calculator", "Goal Calculator"))

st.sidebar.markdown("---")
st.sidebar.write("Created by Ranjana Bhise")


if mode == "Future Value Calculator":
    st.header("Future Value Calculator")

    p = st.number_input("Monthly Investment (₹)", min_value=500, value=5000, step=500, help="Amount you plan to invest every month.")
    r = st.slider("Expected Annual Return (%)", 1.0, 30.0, 12.0, 0.5, help="The estimated annual growth rate of your investment.")
    t = st.slider("Investment Tenure (Years)", 1, 40, 10, help="The total duration of your investment.")

    n = t * 12
    m = sip_calc(p, r, t)
    inv = p * n
    gain = m - inv

    #Results
    st.markdown("---")
    st.subheader("📊 Investment Results")

    col1, col2, col3 = st.columns(3)
    col1.metric(label="Total Invested", value=f"₹ {inv:,.0f}")
    col2.metric(label="Wealth Gained", value=f"₹ {gain:,.0f}")
    col3.metric(label="Future Value", value=f"₹ {m:,.0f}")


elif mode == "Goal Calculator":
    st.header("Goal Calculator")

    gain = st.number_input("Desired Wealth Gain (₹)", min_value=10000, value=1000000, step=25000, help="The amount of profit you want to earn over the tenure.")
    r = st.slider("Expected Annual Return (%)", 1.0, 30.0, 12.0, 0.5, help="The estimated annual growth rate of your investment.")
    t = st.slider("Investment Tenure (Years)", 1, 40, 10, help="The duration in which you want to achieve your goal.")

    p_needed = find_sip(gain, r, t)

    #Result
    st.markdown("---")
    st.subheader("🎯 Required Monthly Investment")

    if p_needed == float('inf'):
        st.error("This goal is not achievable with the given return rate and tenure. Please increase tenure or expected return.")
    else:
        st.metric(
            label=f"To gain ₹{gain:,.0f} in {t} years at {r}% return, you need a monthly SIP of:",
            value=f"₹ {p_needed:,.0f}"
        )

        with st.expander("Show Verification Details"):
            inv_total = p_needed * t * 12
            m_final = inv_total + gain
            st.write(f"Investing this amount will result in:")
            st.write(f"- **Total Investment:** ₹{inv_total:,.0f}")
            st.write(f"- **Final Maturity Value:** ₹{m_final:,.0f}")
