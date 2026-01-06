import streamlit as st
import numpy as np
import pickle
import base64

# -----------------------
# Page Configuration
# -----------------------
st.set_page_config(
    page_title="Air Quality Prediction System",
    page_icon="🌍",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# -----------------------
# Function to Load Background Image
# -----------------------
def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        return ""

# Try to load background image (check multiple formats)
bg_image = ""
for image_name in ["background.jpg", "background.png", "background.jpeg", "Background.jpg", "Background.png"]:
    bg_image = get_base64_image(image_name)
    if bg_image:
        break

if not bg_image:
    st.warning("⚠️ Background image not found. Please add 'background.jpg' or 'background.png' to your project folder.")

# -----------------------
# Custom CSS Styling with Background Image
# -----------------------
st.markdown(f"""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Global Background - Lighter Overlay for Better Image Visibility */
    .stApp {{
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.4) 0%, rgba(255, 250, 240, 0.4) 50%, rgba(255, 245, 245, 0.4) 100%), 
                    url('data:image/jpeg;base64,{bg_image}') center/cover fixed !important;
        font-family: 'Poppins', sans-serif;
    }}
    
    .main {{
        background: transparent !important;
    }}
    
    section[data-testid="stAppViewContainer"] {{
        background: transparent !important;
    }}
    
    [data-testid="stAppViewContainer"] > .main {{
        background: transparent !important;
    }}
    
    /* Background Pattern Overlay - Softer */
    .stApp::before {{
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 20% 50%, rgba(255, 255, 255, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(255, 255, 255, 0.1) 0%, transparent 50%);
        z-index: 0;
        pointer-events: none;
    }}
    
    [data-testid="stHeader"] {{
        background: transparent !important;
    }}
    
    /* White Card Container */
    .main .block-container {{
        background: rgba(255, 255, 255, 0.98);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 3rem 2.5rem;
        box-shadow: 0 25px 70px rgba(0, 0, 0, 0.25);
        max-width: 850px;
        margin-top: 2rem;
        margin-bottom: 2rem;
        position: relative;
        z-index: 1;
    }}
    
    /* Custom Container Styles */
    .title-container {{
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
        border: 2px solid rgba(255, 255, 255, 0.5);
    }}
    
    .tech-container {{
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.5rem 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
        border: 2px solid rgba(255, 255, 255, 0.5);
    }}
    
    /* Title Styling - Black Text */
    h1 {{
        color: #000000 !important;
        font-weight: 700 !important;
        text-align: center;
        font-size: 2.5rem !important;
        margin-bottom: 0.5rem !important;
        text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.5);
    }}
    
    /* Description Text - Black */
    .stMarkdown p {{
        color: #000000 !important;
        line-height: 1.8;
        font-size: 1.05rem;
        text-align: center;
        font-weight: 500;
    }}
    
    /* Section Headers - Black */
    h3 {{
        color: #000000 !important;
        font-weight: 700 !important;
        margin-top: 2rem !important;
        margin-bottom: 1.2rem !important;
        border-left: 5px solid #ff6b6b;
        padding-left: 15px;
        font-size: 1.5rem !important;
    }}
    
    /* Markdown Lists - Black Text */
    .stMarkdown ul {{
        padding-left: 25px;
        margin: 1rem 0;
    }}
    
    .stMarkdown li {{
        color: #000000 !important;
        margin-bottom: 12px;
        font-size: 1.05rem;
        line-height: 1.6;
        font-weight: 500;
    }}
    
    .stMarkdown li strong {{
        color: #000000 !important;
        font-weight: 700;
    }}
    
    /* Input Fields */
    .stNumberInput > div > div > input {{
        background-color: #ffffff;
        border: 2px solid #d0d0d0;
        border-radius: 10px;
        padding: 13px 16px;
        font-size: 16px;
        color: #000000;
        font-weight: 600;
        transition: all 0.3s ease;
    }}
    
    .stNumberInput > div > div > input:focus {{
        border-color: #ff6b6b;
        background-color: #ffffff;
        box-shadow: 0 0 0 4px rgba(255, 107, 107, 0.15);
        outline: none;
    }}
    
    .stNumberInput > div > div > input:hover {{
        border-color: #999999;
    }}
    
    /* Input Labels - Darker Black */
    .stNumberInput > label {{
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        margin-bottom: 8px !important;
        text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8);
    }}
    
    /* Buttons - Pastel Colors */
    .stButton > button {{
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 0.85rem 2.5rem;
        font-size: 16px;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 6px 20px rgba(255, 107, 107, 0.35);
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    
    .stButton > button:hover {{
        background: linear-gradient(135deg, #ee5a6f 0%, #d63447 100%);
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(255, 107, 107, 0.45);
    }}
    
    .stButton > button:active {{
        transform: translateY(-1px);
    }}
    
    /* Success Message */
    .stSuccess {{
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border-left: 5px solid #28a745;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #155724 !important;
        font-weight: 600;
        font-size: 1.1rem;
    }}
    
    .stSuccess p {{
        color: #155724 !important;
        margin: 0 !important;
    }}
    
    /* Error Message */
    .stError {{
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        border-left: 5px solid #dc3545;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #721c24 !important;
        font-weight: 600;
        font-size: 1.1rem;
    }}
    
    .stError p {{
        color: #721c24 !important;
        margin: 0 !important;
    }}
    
    /* Warning Message */
    .stWarning {{
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        border-left: 5px solid #ffc107;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #856404 !important;
        font-weight: 600;
        font-size: 1.1rem;
    }}
    
    .stWarning p {{
        color: #856404 !important;
        margin: 0 !important;
    }}
    
    /* Info Box */
    .stInfo {{
        background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
        border-left: 5px solid #17a2b8;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #0c5460 !important;
    }}
    
    .stInfo p {{
        color: #0c5460 !important;
        margin: 0.3rem 0 !important;
    }}
    
    /* Result Section - Black Text */
    [data-testid="stSubheader"] {{
        color: #000000 !important;
        font-weight: 700 !important;
        text-align: center;
        padding: 1.2rem 0;
        border-bottom: 3px solid #ff6b6b;
        margin-bottom: 1.8rem !important;
        font-size: 1.8rem !important;
    }}
    
    /* Divider */
    hr {{
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #ff6b6b, transparent);
        margin: 2.5rem 0;
    }}
    
    /* Spinner */
    .stSpinner > div {{
        border-top-color: #ff6b6b !important;
    }}
    
    /* Hide Streamlit Branding */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Responsive Design */
    @media (max-width: 768px) {{
        .main .block-container {{
            padding: 2rem 1.5rem;
            margin: 1rem 0.5rem;
        }}
        
        h1 {{
            font-size: 2rem !important;
        }}
        
        h3 {{
            font-size: 1.3rem !important;
        }}
        
        .stButton > button {{
            padding: 0.7rem 1.5rem;
            font-size: 14px;
        }}
    }}
    
    /* Animation for page load */
    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    .main .block-container {{
        animation: fadeInUp 0.7s ease-out;
    }}
    
    /* Custom scrollbar - Pastel */
    ::-webkit-scrollbar {{
        width: 12px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: rgba(255, 255, 255, 0.3);
        border-radius: 10px;
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        border-radius: 10px;
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: linear-gradient(135deg, #ee5a6f 0%, #d63447 100%);
    }}
</style>
""", unsafe_allow_html=True)

# -----------------------
# Session State
# -----------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

# -----------------------
# HOME PAGE
# -----------------------
if st.session_state.page == "home":

    # Title Container
    st.markdown("""
        <div class="title-container">
            <h1 style='color: #000000; font-weight: 700; text-align: center; font-size: 2.5rem; margin-bottom: 0.5rem; text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.5);'>
                🌍 Air Quality & Health Impact Prediction
            </h1>
            <div style='text-align: center; padding: 0.5rem 0;'>
                <p style='font-size: 1.15rem; color: #000000; line-height: 1.8; font-weight: 500;'>
                    This application uses <strong style='color: #000000;'>Machine Learning</strong> to analyze air pollution data<br>
                    and predict whether the air quality is <strong style='color: #28a745;'>Good</strong> or <strong style='color: #dc3545;'>Bad</strong>,<br>
                    along with possible <strong style='color: #ff6b6b;'>health impacts</strong>.
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Technologies Container
    st.markdown("""
        <div class="tech-container">
            <h3 style='color: #000000; font-weight: 700; margin-top: 0.5rem; margin-bottom: 1.2rem; border-left: 5px solid #ff6b6b; padding-left: 15px; font-size: 1.5rem;'>
                🔬 Technologies Used
            </h3>
            <ul style='padding-left: 25px; margin: 1rem 0; list-style-type: none;'>
                <li style='color: #000000; margin-bottom: 12px; font-size: 1.05rem; line-height: 1.6; font-weight: 500;'>
                    🐍 <strong>Python</strong> - Core programming language
                </li>
                <li style='color: #000000; margin-bottom: 12px; font-size: 1.05rem; line-height: 1.6; font-weight: 500;'>
                    📊 <strong>Pandas & NumPy</strong> - Data processing and analysis
                </li>
                <li style='color: #000000; margin-bottom: 12px; font-size: 1.05rem; line-height: 1.6; font-weight: 500;'>
                    🤖 <strong>Scikit-Learn</strong> - Machine learning algorithms
                </li>
                <li style='color: #000000; margin-bottom: 12px; font-size: 1.05rem; line-height: 1.6; font-weight: 500;'>
                    🎨 <strong>Streamlit</strong> - Interactive web application
                </li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 PREDICT AIR QUALITY", use_container_width=True):
            st.session_state.page = "predict"
            st.rerun()

# -----------------------
# PREDICTION PAGE
# -----------------------
elif st.session_state.page == "predict":

    st.markdown("""
        <h1 style='color: #000000; font-weight: 700; text-align: center; font-size: 2.5rem; margin-bottom: 1rem; text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.8);'>
            🔍 Air Quality Prediction
        </h1>
    """, unsafe_allow_html=True)

    # Load Models
    try:
        with open("models/air_quality_model.pkl", "rb") as f:
            air_model = pickle.load(f)

        with open("models/health_impact_model.pkl", "rb") as f:
            health_model = pickle.load(f)

        with open("models/scaler.pkl", "rb") as f:
            scaler = pickle.load(f)
    except FileNotFoundError:
        st.error("⚠️ Model files not found. Please ensure all model files are in the 'models' folder.")
        st.stop()

    st.markdown("<p style='text-align: center; color: #000000; margin-bottom: 2rem; font-size: 1.1rem; font-weight: 700; text-shadow: 1px 1px 3px rgba(255, 255, 255, 0.8);'>Enter the environmental parameters below to get air quality prediction</p>", unsafe_allow_html=True)

    # Create two columns for better layout
    col1, col2 = st.columns(2)

    with col1:
        PM10 = st.number_input("PM10 (µg/m³)", 0.0, 500.0, 50.0, help="Particulate Matter 10 micrometers")
        NO2 = st.number_input("NO₂ (ppb)", 0.0, 200.0, 20.0, help="Nitrogen Dioxide")
        O3 = st.number_input("O₃ (ppb)", 0.0, 300.0, 40.0, help="Ozone")
        Humidity = st.number_input("Humidity (%)", 0.0, 100.0, 60.0)

    with col2:
        PM2_5 = st.number_input("PM2.5 (µg/m³)", 0.0, 500.0, 30.0, help="Particulate Matter 2.5 micrometers")
        SO2 = st.number_input("SO₂ (ppb)", 0.0, 200.0, 10.0, help="Sulfur Dioxide")
        Temperature = st.number_input("Temperature (°C)", -10.0, 60.0, 30.0)
        WindSpeed = st.number_input("Wind Speed (km/h)", 0.0, 50.0, 10.0)

    st.markdown("---")

    # Create columns for buttons
    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        predict_button = st.button("🔮 PREDICT", use_container_width=True)

    if predict_button:
        with st.spinner("🔄 Analyzing air quality data..."):
            input_data = np.array([[PM10, PM2_5, NO2, SO2, O3, Temperature, Humidity, WindSpeed]])
            input_scaled = scaler.transform(input_data)

            air_pred = air_model.predict(input_scaled)[0]
            health_pred = health_model.predict(input_scaled)[0]

        st.markdown("---")
        st.subheader("📊 Prediction Results")

        # Display results in columns
        result_col1, result_col2 = st.columns(2)

        with result_col1:
            if air_pred == 1:
                st.error("❌ **Air Quality: BAD**")
            else:
                st.success("✅ **Air Quality: GOOD**")

        with result_col2:
            if health_pred == 1:
                st.warning("⚠️ **Health Impact: HIGH RISK**")
            else:
                st.success("🟢 **Health Impact: LOW RISK**")

        # Additional information
        st.markdown("---")
        
        if air_pred == 1 or health_pred == 1:
            st.info("""
            **📌 Safety Recommendations:**
            
            - Avoid outdoor activities and exercise
            - Wear N95 or KN95 masks when going outside
            - Keep windows and doors closed
            - Use air purifiers indoors
            - Monitor air quality regularly
            - Vulnerable groups should stay indoors
            """)
        else:
            st.info("""
            **📌 Recommendations:**
            
            - Air quality is safe for outdoor activities
            - Continue monitoring air quality regularly
            - Stay hydrated and maintain good health
            - Be aware of vulnerable groups around you
            """)

    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("⬅️ BACK TO HOME", use_container_width=True):
            st.session_state.page = "home"
            st.rerun()