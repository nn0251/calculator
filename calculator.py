import streamlit as st

# PC और मोबाइल दोनों के लिए 'Centered' लेआउट बेस्ट है अगर हम विड्थ कंट्रोल करें
st.set_page_config(page_title="Calculator", layout="centered")

# --- RESPONSIVE & MODERN CSS ---
st.markdown("""
    <style>
    /* पूरे ऐप का बैकग्राउंड (Modern Dark) */
    .main {
        background-color: #171717;
    }
    
    /* कैलकुलेटर का मुख्य कंटेनर */
    .block-container {
        max-width: 450px; /* PC पर इसे ज्यादा चौड़ा नहीं होने देगा */
        padding-top: 2rem;
    }

    /* मॉडर्न बटन स्टाइल: नो कैप्सूल, शार्प राउंडेड कोर्नर्स */
    .stButton > button {
        width: 100%;
        height: 75px; 
        background-color: #262626; /* Windows 11 जैसा डार्क ग्रे */
        color: #ffffff;
        border-radius: 8px; /* मॉडर्न टच - हल्का सा राउंड */
        border: 1px solid #333;
        font-size: 24px;
        font-weight: 500;
        margin-bottom: -10px;
        transition: background 0.2s, transform 0.1s;
    }

    /* मोबाइल पर बटनों की ऊंचाई थोड़ी कम करना ताकि सब दिखे */
    @media (max-width: 600px) {
        .stButton > button {
            height: 65px;
            font-size: 20px;
        }
    }

    /* Hover & Active Effects */
    .stButton > button:hover {
        background-color: #323232;
        border-color: #444;
        color: #ffffff;
    }
    .stButton > button:active {
        transform: scale(0.95); /* दबाने पर दबने वाला फील */
    }

    /* इक्वल (=) बटन को प्रो लुक देना */
    div.stButton > button[kind="primary"] {
        background-color: #0067b8; /* Microsoft Blue */
        border: none;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #0078d4;
    }

    /* डिस्प्ले बॉक्स: एकदम क्लीन */
    .display-box {
        background-color: #171717;
        padding: 20px;
        text-align: right;
        min-height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: flex-end;
    }
    </style>
    """, unsafe_allow_html=True)

# --- LOGIC ---
if "display" not in st.session_state:
    st.session_state.display = "0"

# डिस्प्ले यूनिट (HTML/CSS के साथ)
st.markdown(f"""
    <div class="display-box">
        <h1 style='color: white; font-size: 50px; margin: 0; font-family: sans-serif;'>{st.session_state.display}</h1>
    </div>
    """, unsafe_allow_html=True)

# --- GRID LAYOUT ---
# बटनों की बनावट (Windows Standard के हिसाब से)
def btn(label, type="secondary"):
    if col.button(label, key=label, type="primary" if type=="primary" else "secondary"):
        if label == "C": st.session_state.display = "0"
        elif label == "=":
            try:
                # सिम्बल्स को मैथ के लिए बदलना
                expr = st.session_state.display.replace("×", "*").replace("÷", "/")
                st.session_state.display = str(eval(expr))
            except:
                st.session_state.display = "Error"
        elif label == "×": st.session_state.display += "×"
        elif label == "÷": st.session_state.display += "÷"
        else:
            if st.session_state.display == "0": st.session_state.display = label
            else: st.session_state.display += label
        st.rerun()

# बटन का जाल (Grid)
grid = [
    ["C", "CE", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["+/-", "0", ".", "="]
]

for row in grid:
    cols = st.columns(4)
    for i, label in enumerate(row):
        col = cols[i]
        btn(label, type="primary" if label == "=" else "secondary")
        