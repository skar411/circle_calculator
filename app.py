import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Circle Area Calculator",
    page_icon="⭕",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #1e293b);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 800;
    color: #60A5FA;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #CBD5E1;
    font-size: 16px;
    margin-bottom: 35px;
}

.result-box {
    background: #1E293B;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #334155;
    text-align: center;
    margin-top: 25px;
}

.result-label {
    color: #94A3B8;
    font-size: 15px;
}

.result-value {
    color: #38BDF8;
    font-size: 36px;
    font-weight: bold;
}

div.stButton > button {
    width: 100%;
    background: #2563EB;
    color: white;
    border-radius: 10px;
    height: 48px;
    font-size: 17px;
    font-weight: bold;
    border: none;
}

div.stButton > button:hover {
    background: #3B82F6;
    color: white;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown(
    '<div class="main-title">⭕ Circle Area Calculator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A simple and professional mathematical calculator</div>',
    unsafe_allow_html=True
)

st.divider()

# Input Section
st.subheader("Circle Information")

r = st.number_input(
    "Enter Circle Radius",
    min_value=0.0,
    value=5.0,
    step=0.5,
    format="%.2f"
)

st.caption("Enter the radius to calculate the area of your circle.")

# Formula Information
with st.expander("View Calculation Formula"):
    st.latex(r"A = 3.14 \times r \times r")

# Calculation
if st.button("Calculate Area", use_container_width=True):
    if r > 0:
        area = 3.14 * r * r

        st.markdown(f"""
        <div class="result-box">
            <div class="result-label">CALCULATED CIRCLE AREA</div>
            <div class="result-value">{area:.2f}</div>
            <div class="result-label">Square Units</div>
        </div>
        """, unsafe_allow_html=True)

        st.success("Calculation completed successfully!")
    else:
        st.warning("Please enter a radius greater than zero.")

# Footer
st.divider()

st.markdown(
    "<center style='color:#94A3B8;'>"
    "Circle Area Calculator | Built with Python & Streamlit"
    "</center>",
    unsafe_allow_html=True
)
