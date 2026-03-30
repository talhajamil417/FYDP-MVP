import streamlit as st
import time

# Mobile-friendly config
st.set_page_config(page_title="Pak-Rent Onboarding", layout="centered")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { width: 100%; border-radius: 8px; height: 3em; background-color: #2e7d32; color: white; font-weight: bold; }
    .card { background: white; padding: 20px; border-radius: 10px; box-shadow: 0px 4px 6px rgba(0,0,0,0.1); margin-bottom: 20px; }
    h1, h2, h3 { color: #1e3d59; }
    </style>
    """, unsafe_allow_html=True)

# --- APP MEMORY (SESSION STATE) ---
if 'page' not in st.session_state: st.session_state.page = 'language'
if 'lang' not in st.session_state: st.session_state.lang = 'EN'
if 'role' not in st.session_state: st.session_state.role = ''
if 'machines' not in st.session_state: st.session_state.machines = []

# --- LANGUAGE DICTIONARY ---
t = {
    'EN': {
        'select_lang': 'Select Language',
        'who_are_you': 'Who are you registering as?',
        'contractor': 'Contractor',
        'supplier': 'Supplier (Equipment Owner)',
        'transporter': 'Transporter',
        'phone_step': 'Step 1: Phone Verification',
        'nadra_step': 'Step 2: NADRA Verification',
        'secp_step': 'Step 3: SECP Verification',
        'bank_step': 'Step 4: Bank Details',
        'machine_step': 'Step 5: Add Equipment',
        'complete': 'Onboarding Complete! ✅',
        'next': 'Next ➔',
        'verify': 'Verify'
    },
    'UR': {
        'select_lang': 'زبان منتخب کریں',
        'who_are_you': 'آپ کس حیثیت سے رجسٹر ہو رہے ہیں؟',
        'contractor': 'ٹھیکیدار (Contractor)',
        'supplier': 'سپلائر (Supplier)',
        'transporter': 'ٹرانسپورٹر (Transporter)',
        'phone_step': 'مرحلہ 1: فون کی تصدیق',
        'nadra_step': 'مرحلہ 2: نادرا کی تصدیق',
        'secp_step': 'مرحلہ 3: SECP کی تصدیق',
        'bank_step': 'مرحلہ 4: بینک کی تفصیلات',
        'machine_step': 'مرحلہ 5: مشینری شامل کریں',
        'complete': 'رجسٹریشن مکمل ہو گئی! ✅',
        'next': 'اگلا ➔',
        'verify': 'تصدیق کریں'
    }
}

lang = st.session_state.lang
txt = t[lang]

# --- NAVIGATION HELPER ---
def next_page(page_name):
    st.session_state.page = page_name

# ==========================================
# 1. LANGUAGE SELECTION
# ==========================================
if st.session_state.page == 'language':
    st.markdown('<div class="card" style="text-align:center;">', unsafe_allow_html=True)
    st.image("https://cdn-icons-png.flaticon.com/512/814/814513.png", width=80)
    st.title("Pak-Rent")
    st.subheader("Choose your language / اپنی زبان منتخب کریں")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("English"):
            st.session_state.lang = 'EN'
            next_page('role')
    with col2:
        if st.button("اردو (Urdu)"):
            st.session_state.lang = 'UR'
            next_page('role')
    st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# 2. ROLE SELECTION
# ==========================================
elif st.session_state.page == 'role':
    st.title(txt['who_are_you'])
    if st.button(f"🏗️ {txt['contractor']}"):
        st.session_state.role = 'Contractor'
        next_page('phone')
    if st.button(f"🚜 {txt['supplier']}"):
        st.session_state.role = 'Supplier'
        next_page('phone')
    if st.button(f"🚚 {txt['transporter']}"):
        st.session_state.role = 'Transporter'
        next_page('phone')

# ==========================================
# 3. PHONE VERIFICATION (All Roles)
# ==========================================
elif st.session_state.page == 'phone':
    st.title(txt['phone_step'])
    st.text_input("Enter Mobile Number (+92)", placeholder="300 1234567")
    otp = st.text_input("Enter 4-Digit OTP", type="password")
    
    if st.button(txt['verify']):
        if otp:
            with st.spinner("Verifying OTP..."):
                time.sleep(1)
            st.success("Phone Verified!")
            time.sleep(0.5)
            next_page('nadra')
        else:
            st.error("Please enter OTP")

# ==========================================
# 4. NADRA VERIFICATION (All Roles)
# ==========================================
elif st.session_state.page == 'nadra':
    st.title(txt['nadra_step'])
    st.info("Upload CNIC to verify identity against NADRA database.")
    st.file_uploader("Upload Front of CNIC", type=['jpg', 'png'])
    st.file_uploader("Upload Back of CNIC", type=['jpg', 'png'])
    st.text_input("CNIC Number", placeholder="12345-1234567-1")
    
    if st.button(txt['verify']):
        with st.spinner("Connecting to NADRA API..."):
            time.sleep(1.5)
        st.success("Identity Verified!")
        time.sleep(0.5)
        if st.session_state.role == 'Transporter':
            next_page('bank') # Transporter skips SECP
        else:
            next_page('secp') # Contractor/Supplier go to SECP

# ==========================================
# 5. SECP VERIFICATION (Contractor & Supplier)
# ==========================================
elif st.session_state.page == 'secp':
    st.title(txt['secp_step'])
    st.text_input("Company Name")
    st.text_input("SECP Incorporation Number", placeholder="e.g., 0123456")
    
    if st.button(txt['verify']):
        with st.spinner("Checking SECP Registry..."):
            time.sleep(1.5)
        st.success("Company Verified!")
        time.sleep(0.5)
        next_page('bank')

# ==========================================
# 6. BANK DETAILS (All Roles)
# ==========================================
elif st.session_state.page == 'bank':
    st.title(txt['bank_step'])
    st.selectbox("Bank Name", ["HBL", "Meezan Bank", "Allied Bank", "UBL", "SadaPay / Nayapay"])
    st.text_input("Account Title (Name)")
    st.text_input("IBAN / Account Number")
    
    if st.button("Link Bank Account"):
        with st.spinner("Verifying via 1Link..."):
            time.sleep(1)
        st.success("Bank Account Linked Successfully! 🎉")
        time.sleep(1)
        
        if st.session_state.role == 'Contractor':
            next_page('complete')
        else:
            next_page('assets') # Supplier/Transporter add equipment/vehicles

# ==========================================
# 7. ADD ASSETS (Supplier / Transporter)
# ==========================================
elif st.session_state.page == 'assets':
    if st.session_state.role == 'Supplier':
        st.title(txt['machine_step'])
        m_name = st.text_input("Machine Type", placeholder="e.g., 20-Ton Excavator")
        m_rate = st.number_input("Daily Rental Rate (PKR)", min_value=1000, step=500)
    else:
        st.title("Step 5: Add Transport Vehicle")
        m_name = st.text_input("Vehicle Type", placeholder="e.g., Flatbed Trailer")
        m_rate = st.number_input("Per KM Rate (PKR)", min_value=100, step=50)

    st.file_uploader("Upload Images", type=['jpg', 'png'], accept_multiple_files=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Add & Finish"):
            st.session_state.machines.append(m_name)
            next_page('complete')
    with col2:
        if st.button("Add & Upload Another"):
            st.session_state.machines.append(m_name)
            st.toast(f"Saved! Add next item.")

# ==========================================
# 8. ONBOARDING COMPLETE
# ==========================================
elif st.session_state.page == 'complete':
    st.title(txt['complete'])
    st.balloons()
    st.markdown(f"""
    <div class="card">
        <h3>Welcome, {st.session_state.role}!</h3>
        <p>Your profile has been verified and is ready to use.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Go to Dashboard"):
        st.info("This is where they enter the main app!")
        # You can add logic here later to restart or show the main app