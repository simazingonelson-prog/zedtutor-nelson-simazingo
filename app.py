import streamlit as st
import sympy as sp
import time
import os
import urllib.request
import urllib.parse

try:
    from groq import Groq
except ImportError:
    Groq = None

st.set_page_config(page_title="ZedTutor | Created by Nelson Simazingo", page_icon="🇿🇲", layout="wide")

with st.sidebar:
    st.title("⚙️ System Control")
    dark_mode = st.toggle("🌙 Dark Mode", value=False)
    st.markdown('<div style="display:inline-block;background:#000;color:#4ADE80;padding:4px 12px;border-radius:20px;font-size:0.8rem;font-weight:700;border:1px solid #4ADE80;margin:0.5rem 0;">● ZEDTUTOR STUDY ENGINE</div>', unsafe_allow_html=True)
    st.divider()
    st.markdown("**Creator:** Nelson Simazingo")
    st.caption("**Math Engine:** SymPy Symbolic CAS")
    st.caption("**Subjects Covered:** 12 ECZ Subjects")

if dark_mode:
    st.markdown("""
    <style>
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] { background-color: #0B1120 !important; color: #F1F5F9 !important; }
        [data-testid="stSidebar"] { background-color: #0F172A !important; border-right: 1px solid #1E293B; }
        h1, h2, h3, h4, p, label, .stMarkdown, [data-testid="stMetricValue"], [data-testid="stMetricLabel"] { color: #F1F5F9 !important; }
        .stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div { background-color: #1E293B !important; color: #F8FAFC !important; border-color: #334155 !important; }
        .hero-banner { background: linear-gradient(135deg, #15803D 0%, #052E16 100%); padding: 1.5rem 2rem; border-radius: 12px; color: white; border-bottom: 5px solid #EF7D00; margin-bottom: 1.5rem; }
        .stButton>button { border-radius: 8px; font-weight: 600; padding: 0.5rem 1.2rem; }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] { background-color: #F8FAFC !important; color: #0F172A !important; }
        [data-testid="stSidebar"] { background-color: #FFFFFF !important; border-right: 1px solid #E2E8F0; }
        h1, h2, h3, h4, p, label, .stMarkdown, [data-testid="stMetricValue"], [data-testid="stMetricLabel"] { color: #0F172A !important; }
        .hero-banner { background: linear-gradient(135deg, #198A00 0%, #0F5200 100%); padding: 1.5rem 2rem; border-radius: 12px; color: white; border-bottom: 5px solid #EF7D00; margin-bottom: 1.5rem; }
        .hero-banner h1, .hero-banner p { color: white !important; }
        .stButton>button { border-radius: 8px; font-weight: 600; padding: 0.5rem 1.2rem; }
    </style>
    """, unsafe_allow_html=True)

def get_answer(prompt):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            api_key = None

    if api_key and Groq:
        for model_id in ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "gemma2-9b-it"]:
            try:
                client = Groq(api_key=api_key.strip())
                res = client.chat.completions.create(
                    model=model_id,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=500,
                    temperature=0.3
                )
                text = res.choices[0].message.content
                return text.replace(r'\[', '$$').replace(r'\]', '$$').replace(r'\(', '$').replace(r'\)', '$')
            except Exception:
                continue

    url = "https://pollinations.ai" + urllib.parse.quote(prompt)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        text = resp.read().decode("utf-8")
        return text.replace(r'\[', '$$').replace(r'\]', '$$').replace(r'\(', '$').replace(r'\)', '$')

st.markdown("""
<div class="hero-banner">
    <div style="display:inline-block;background:#000;color:#4ADE80;padding:4px 12px;border-radius:20px;font-size:0.8rem;font-weight:700;border:1px solid #4ADE80;margin-bottom:0.5rem;">CREATED BY NELSON SIMAZINGO • ALL ECZ SUBJECTS</div>
    <h1 style="margin:0;font-size:2rem;font-weight:800;">ZedTutor</h1>
    <p style="margin:0.3rem 0 0 0;font-size:1rem;">Smart Study Companion & Verified Problem Solver for Zambian Secondary Schools — Created by <strong>Nelson Simazingo</strong></p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs([
    "📚 All-Subject Question Solver",
    "📐 Verified ECZ Math Engine",
    "ℹ️ About & Creator"
])

with tab1:
    c1, c2 = st.columns([1, 1.5], gap="large")
    with c1:
        subject = st.selectbox("1. Choose ECZ Subject:", [
            "Physics (5054)", "Chemistry (5070)", "Biology (5090)",
            "Mathematics Word Problems (4024)", "Additional Mathematics (4030)",
            "Agricultural Science (5037)", "Computer Studies (7010)",
            "Civic Education (2030)", "Geography (2218)", "History (2167)",
            "English Language (1121)", "Commerce / Accounts (7100)"
        ])
        mode = st.selectbox("2. Answer Style:", [
            "Direct Step-by-Step Solution",
            "ECZ Exam Marking Scheme",
            "Simple Beginner Explanation",
            "3 Practice Questions + Answers"
        ])
        sample_q = st.radio("⚡ Quick Demo Questions:", [
            "Type my own question",
            "Physics: What is mass when force is 20N and acceleration is 2 m/s²?",
            "Chemistry: Calculate mass of CaO formed when 50g of CaCO3 is heated. (Ca=40, C=12, O=16)",
            "Biology: State three adaptations of the villus for food absorption.",
            "Civic Education: State four functions of the Electoral Commission of Zambia (ECZ)."
        ])
    with c2:
        default_q = "" if sample_q == "Type my own question" else sample_q.split(": ", 1)[1]
        question = st.text_area("3. Enter Any Question:", value=default_q, height=120)
        if st.button("🚀 Solve Question Now", type="primary", use_container_width=True) and question:
            start_time = time.time()
            with st.spinner("Solving step-by-step..."):
                try:
                    prompt = f"You are a Zambian ECZ {subject} teacher. Give a concise, accurate {mode}. Show formula, steps, and units. Never mention being an AI.\nQuestion: {question}"
                    st.markdown(get_answer(prompt))
                    elapsed = round(time.time() - start_time, 2)
                    st.caption(f"⚡ Solved in **{elapsed} seconds** | ZedTutor by Nelson Simazingo")
                except Exception as e:
                    st.error(f"Could not connect right now: {e}")

with tab2:
    col1, col2 = st.columns([1, 1.2], gap="large")
    with col1:
        topic = st.selectbox("ECZ Mathematics Topic:", [
            "Algebra & Quadratics", "Simultaneous Equations (2 Variables)",
            "Calculus (Differentiation & Integration)", "Trigonometry", "Matrices (2x2)"
        ])
        x, y = sp.symbols('x y')
        if topic == "Algebra & Quadratics":
            op = st.selectbox("Operation:", ["Solve Equation (= 0)", "Factorize Expression", "Expand & Simplify"])
            expr_in = st.text_input("Expression in x:", value="x**2 - 5*x + 6")
        elif topic == "Simultaneous Equations (2 Variables)":
            eq1_in = st.text_input("Equation 1 (LHS = RHS):", value="2*x + 3*y = 13")
            eq2_in = st.text_input("Equation 2 (LHS = RHS):", value="5*x - y = 7")
        elif topic == "Calculus (Differentiation & Integration)":
            op = st.selectbox("Operation:", ["Differentiate (dy/dx)", "Integrate (∫ f(x) dx)"])
            expr_in = st.text_input("Expression in x:", value="3*x**3 - 4*x**2 + 5*x - 2")
        elif topic == "Trigonometry":
            op = st.selectbox("Operation:", ["Simplify Trig Expression", "Solve Trig Equation (= 0)"])
            expr_in = st.text_input("Trig Expression:", value="sin(x)**2 + cos(x)**2 - 1")
        elif topic == "Matrices (2x2)":
            op = st.selectbox("Matrix Operation:", ["Determinant", "Inverse Matrix"])
            m_row1 = st.text_input("Row 1 (comma-separated):", value="4, 7")
            m_row2 = st.text_input("Row 2 (comma-separated):", value="2, 6")
        solve_btn = st.button("🚀 Verify & Explain", type="primary", use_container_width=True)

    with col2:
        if solve_btn:
            try:
                start_time = time.time()
                if topic == "Algebra & Quadratics":
                    expr = sp.sympify(expr_in)
                    if op == "Solve Equation (= 0)":
                        exact_result, problem_desc = sp.solve(expr, x), f"Solve {expr_in} = 0"
                        latex_eq = f"{sp.latex(expr)} = 0 \\implies x = {sp.latex(exact_result)}"
                    elif op == "Factorize Expression":
                        exact_result, problem_desc = sp.factor(expr), f"Factorize {expr_in}"
                        latex_eq = f"{sp.latex(expr)} = {sp.latex(exact_result)}"
                    else:
                        exact_result, problem_desc = sp.expand(sp.simplify(expr)), f"Expand {expr_in}"
                        latex_eq = f"{sp.latex(expr)} = {sp.latex(exact_result)}"
                elif topic == "Simultaneous Equations (2 Variables)":
                    lhs1, rhs1 = eq1_in.split("=")
                    lhs2, rhs2 = eq2_in.split("=")
                    exact_result = sp.solve((sp.Eq(sp.sympify(lhs1), sp.sympify(rhs1)), sp.Eq(sp.sympify(lhs2), sp.sympify(rhs2))), (x, y))
                    problem_desc = f"Solve {eq1_in} and {eq2_in}"
                    latex_eq = f"x = {sp.latex(exact_result[x])}, \\quad y = {sp.latex(exact_result[y])}"
                elif topic == "Calculus (Differentiation & Integration)":
                    expr = sp.sympify(expr_in)
                    if op == "Differentiate (dy/dx)":
                        exact_result, problem_desc = sp.diff(expr, x), f"Differentiate {expr_in}"
                        latex_eq = f"\\frac{{d}}{{dx}}\\left({sp.latex(expr)}\\right) = {sp.latex(exact_result)}"
                    else:
                        exact_result, problem_desc = sp.integrate(expr, x), f"Integrate {expr_in}"
                        latex_eq = f"\\int \\left({sp.latex(expr)}\\right) dx = {sp.latex(exact_result)} + c"
                elif topic == "Trigonometry":
                    expr = sp.sympify(expr_in)
                    exact_result = sp.trigsimp(expr) if op == "Simplify Trig Expression" else sp.solve(expr, x)
                    problem_desc = f"{op}: {expr_in}"
                    latex_eq = f"{sp.latex(expr)} \\rightarrow {sp.latex(exact_result)}"
                elif topic == "Matrices (2x2)":
                    M = sp.Matrix([[sp.sympify(v.strip()) for v in m_row1.split(",")], [sp.sympify(v.strip()) for v in m_row2.split(",")]])
                    exact_result = M.det() if op == "Determinant" else M.inv()
                    problem_desc = f"Find {op} of {M.tolist()}"
                    latex_eq = f"\\text{{{op}}} = {sp.latex(exact_result)}"

                st.success("✅ **SymPy Verified Answer:**")
                st.latex(latex_eq)
                prompt = f"ECZ Math teacher: show brief step-by-step working for {problem_desc}. Final answer: {exact_result}."
                st.markdown(get_answer(prompt))
                elapsed = round(time.time() - start_time, 2)
                st.caption(f"⚡ Solved in **{elapsed} seconds** | ZedTutor by Nelson Simazingo")
            except Exception as e:
                st.error(f"⚠️ Check input syntax: {e}")

with tab3:
    st.subheader("About ZedTutor")
    st.markdown("**ZedTutor** was created by **Nelson Simazingo** to help Zambian secondary school pupils solve Mathematics, Science, and Humanities questions step-by-step according to the ECZ syllabus.")
    m1, m2, m3 = st.columns(3)
    m1.metric("Creator", "Nelson Simazingo", "Zambia")
    m2.metric("Subjects Supported", "12 ECZ Subjects", "Math, Sciences & Humanities")
    m3.metric("Math Accuracy", "100% Verified", "Symbolic Engine")

st.markdown("---")
st.markdown("<center><strong>ZedTutor</strong> — Created by <strong>Nelson Simazingo</strong></center>", unsafe_allow_html=True)
