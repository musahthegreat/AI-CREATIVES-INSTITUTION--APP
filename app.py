import streamlit as st

st.set_page_config(
    page_title="AI Creatives Learning Institution",
    page_icon="🎨",
    layout="wide",
)

# ---------- STYLING ----------
st.markdown("""
<style>
.main-title {font-size:3rem;font-weight:700;text-align:center;}
.subtitle {text-align:center;color:gray;}
.card {
    padding:20px;border-radius:12px;
    border:1px solid #ddd;margin-bottom:15px;
}
</style>
""", unsafe_allow_html=True)

# ---------- DATA ----------
courses = {
    "Graphic Design": ["Color Theory", "Typography", "Brand Identity", "UI/UX Basics", "Canva & Adobe"],
    "Photography": ["Camera Basics", "Lighting", "Composition", "Portraits", "Editing"],
    "Videography": ["Storytelling", "Shooting", "Editing", "Audio", "Cinematic Effects"],
    "AI Content Creation": ["Prompt Engineering", "AI Images", "AI Video", "Automation", "Publishing"],
    "Digital Marketing": ["Social Media", "SEO", "Ads", "Analytics", "Brand Growth"]
}

practicals = [
    "Create a complete business brand identity.",
    "Produce a 60-second social media advert.",
    "Design a professional portfolio website mockup.",
    "Generate AI-powered campaign materials.",
    "Build a weekly creator content strategy."
]

prompts = [
    "Create a viral TikTok script for young entrepreneurs.",
    "Generate 30 social media content ideas for a fashion brand.",
    "Write a cinematic motivational video narration.",
    "Create a complete content calendar for a creator.",
    "Generate engaging captions for Instagram Reels."
]

# ---------- HEADER ----------
st.markdown('<div class="main-title">🎨 AI Creatives Learning Institution</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Learn • Practice • Create • Collaborate</div>', unsafe_allow_html=True)
st.divider()

menu = st.sidebar.selectbox(
    "Navigation",
    ["Dashboard", "Courses", "Practical Lab", "AI Prompt Studio",
     "Community Hub", "Career Center", "About Institution"]
)

# ---------- DASHBOARD ----------
if menu == "Dashboard":
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Courses", len(courses))
    c2.metric("Practical Projects", len(practicals))
    c3.metric("AI Prompts", len(prompts))
    c4.metric("Community", "Active")

    st.subheader("Featured Programs")
    for course in courses:
        st.markdown(f"<div class='card'><h4>{course}</h4><p>Professional training program with practical assignments.</p></div>", unsafe_allow_html=True)

# ---------- COURSES ----------
elif menu == "Courses":
    st.header("📚 Professional Courses")
    course = st.selectbox("Choose Program", list(courses.keys()))

    st.subheader(course)
    st.write("Curriculum Modules:")
    for m in courses[course]:
        st.success(m)

    st.progress(0.35, text="Sample learning progress")

# ---------- PRACTICALS ----------
elif menu == "Practical Lab":
    st.header("🛠 Practical Laboratory")

    for i, task in enumerate(practicals, 1):
        st.info(f"Project {i}: {task}")

    st.subheader("Submit Assignment")
    title = st.text_input("Project Title")
    desc = st.text_area("Project Description")
    upload = st.file_uploader("Upload Supporting File")

    if st.button("Submit Project"):
        if title and desc:
            st.success("Project submitted successfully.")

# ---------- PROMPTS ----------
elif menu == "AI Prompt Studio":
    st.header("🤖 AI Prompt Studio")

    for p in prompts:
        st.code(p)

    st.subheader("Prompt Generator")
    niche = st.selectbox("Content Niche", ["Business", "Education", "Fashion", "Technology", "Motivation"])

    if st.button("Generate Sample Prompt"):
        st.success(f"Create a high-engagement {niche} TikTok video with storytelling, strong hooks and call-to-action.")

# ---------- COMMUNITY ----------
elif menu == "Community Hub":
    st.header("🌍 Community Hub")

    name = st.text_input("Your Name")
    post = st.text_area("Share an idea, project or opportunity")

    if st.button("Publish Post"):
        if name and post:
            st.success("Post published.")
            st.markdown(f"### {name}")
            st.write(post)

    st.subheader("Community Discussions")
    st.write("• How are you using AI in content creation?")
    st.write("• Share your latest portfolio.")
    st.write("• Collaborate with other creators.")

# ---------- CAREER ----------
elif menu == "Career Center":
    st.header("🚀 Career Center")

    st.markdown("""
    ### Career Paths
    - Graphic Designer
    - Social Media Manager
    - Content Creator
    - Video Editor
    - Creative Director
    - AI Content Specialist
    """)

    st.subheader("Portfolio Checklist")
    checklist = [
        "Professional Bio",
        "Portfolio Website",
        "Sample Projects",
        "Social Media Presence",
        "Client Testimonials"
    ]

    for item in checklist:
        st.checkbox(item)

# ---------- ABOUT ----------
elif menu == "About Institution":
    st.header("About AI Creatives Learning Institution")
    st.write("""
    AI Creatives Learning Institution empowers creatives through modern education,
    AI tools, practical learning and collaborative communities.

    Mission: Develop world-class creators equipped for the digital economy.
    """)

st.divider()
st.caption("© 2026 AI Creatives Learning Institution | Professional Edition")
