import streamlit as st
from openai import OpenAI
# Store generated result
if "tweets" not in st.session_state:
    st.session_state.tweets = None
st.markdown("""
<style>

.stApp {
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
color:white;
}

/* Title */
.big-title {
font-size:48px;
font-weight:800;
text-align:center;
color:white;
}

.subtitle {
text-align:center;
font-size:18px;
color:#e0e0e0;
margin-bottom:30px;
}

/* INPUT LABELS */
label {
color:white !important;
font-weight:600;
}

/* INPUT BOXES */
input, textarea, select {
background-color:#f5f5f5 !important;
color:black !important;
border-radius:6px !important;
}

/* STREAMLIT INPUT CONTAINERS */
.stTextInput input {
background-color:#f5f5f5;
color:black;
}

.stTextArea textarea {
background-color:#f5f5f5;
color:black;
}

.stSelectbox div[data-baseweb="select"] {
background-color:#f5f5f5;
color:black;
}

/* BUTTON */
button[kind="primary"] {
background:#1DA1F2 !important;
color:white !important;
border:none;
border-radius:8px;
font-weight:bold;
}

/* TWEET BOX */
.tweet-box {
background:#111;
padding:15px;
border-radius:10px;
margin-bottom:12px;
border-left:4px solid #1DA1F2;
}

</style>
""", unsafe_allow_html=True)
# -------------------------------
# HERO SECTION
# -------------------------------
st.markdown(
"""
<div class='big-title'>✨ AI Tweet Generator</div>
<div class='subtitle'>
Turn boring brand briefs into scroll-stopping tweets.<br>
Because your brand deserves better than "Launching soon 🚀".
</div>
""",
unsafe_allow_html=True
)

st.markdown("""
<div style="
background: rgba(255,255,255,0.08);
padding:16px;
border-radius:10px;
text-align:center;
font-size:16px;
color:white;
margin-bottom:20px;
border:1px solid rgba(255,255,255,0.15);
">
💡 Give us your brand details and we'll generate tweets so good your social media manager might feel threatened.
</div>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* RED BUTTON */
div.stButton > button {
background-color: #ff4b4b;
color: white;
border-radius: 8px;
border: none;
font-weight: bold;
padding: 10px 20px;
}

div.stButton > button:hover {
background-color: #ff2b2b;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# OPENROUTER CLIENT
# -------------------------------
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"]
)

# -------------------------------
# INPUT FORM
# -------------------------------
col1, col2 = st.columns(2)

with col1:
    brand = st.text_input("🏷 Brand Name")
    industry = st.text_input("📦 Industry / Category")

with col2:
    objective = st.selectbox(
        "🎯 Campaign Objective",
        ["Engagement", "Promotion", "Brand Awareness"]
    )
    tweet_style = st.selectbox(
        "🎨 Tweet Style",
        ["Balanced","Viral","Meme","Professional","Storytelling"]
    )

product = st.text_area(
    "🧾 Describe the product or service",
    placeholder="Example: Premium running shoes designed for marathon athletes"
)


# CREATE PROMPT FIRST
prompt = f"""
You are a professional social media strategist.

Analyze the following brand information and infer the brand voice.

Brand Name: {brand}
Industry: {industry}
Campaign Objective: {objective}
Product Description: {product}

Step 1:
Identify the brand voice including:
- tone
- target audience
- communication style
- content themes

Step 2:
Generate 10 tweets in that voice.

Rules:
- Each tweet must be under 280 characters
- Include 1–2 relevant hashtags
- Do NOT include labels like promotional or informative
- Tweets should sound like real brand posts

Output format:

Brand Voice Summary:
- bullet points

Tweets:
1.
2.
3.
...
10.
"""
# -------------------------------
# GENERATE BUTTON
# -------------------------------
if st.button("🚀 Generate Viral Tweets"):

    if not brand or not product:
        st.warning("⚠️ Please enter at least the brand name and product description.")
        st.stop()

    with st.spinner("Analyzing brand voice and generating tweets..."):

        response = client.chat.completions.create(
            model="deepseek/deepseek-chat",
            messages=[{"role": "user", "content": prompt}]
        )

        st.session_state.tweets = response.choices[0].message.content
       # DISPLAY GENERATED TWEETS
if st.session_state.tweets:

    st.divider()

    st.subheader("✨ Generated Brand Voice & Tweets")

    st.markdown(st.session_state.tweets)

    # BUTTON TO GENERATE MORE
    if st.button("🔄 Generate 10 More Tweets"):

        with st.spinner("Generating more tweets..."):

            response = client.chat.completions.create(
                model="deepseek/deepseek-chat",
                messages=[{"role": "user", "content": prompt}]
            )

            st.session_state.tweets = response.choices[0].message.content

            st.rerun()

        response = client.chat.completions.create(
            model="deepseek/deepseek-chat",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

        st.divider()

        st.subheader("✨ Generated Brand Voice & Tweets")

        st.markdown(result)

        st.caption(
        "If these tweets go viral, we accept thank-you messages and free merch."
        )

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")

st.caption("Thank you for using the AI Tweet Generator. Have a tweet day! 🐦")
