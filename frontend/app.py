import streamlit as st
import requests
from PIL import Image
import base64
from io import BytesIO
import time

# Page configuration
st.set_page_config(
    page_title="AI Ad Designer Pro",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    
    .main-header h1 {
        color: white;
        font-size: 3.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.5rem;
        text-shadow: 0 2px 10px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        text-align: center;
        font-size: 1.2rem;
        font-weight: 300;
        max-width: 600px;
        margin: 0 auto;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 12px;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    .card {
        background: white;
        padding: 1.5rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        border: 1px solid #f0f0f0;
        margin-bottom: 1rem;
    }
    
    .parameter-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #e4edf5 100%);
        padding: 1.5rem;
        border-radius: 16px;
        border-left: 5px solid #667eea;
    }
    
    .upload-box {
        border: 2px dashed #667eea;
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        background: rgba(102, 126, 234, 0.05);
        transition: all 0.3s ease;
    }
    
    .upload-box:hover {
        background: rgba(102, 126, 234, 0.1);
        border-color: #764ba2;
    }
    
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
        padding: 0.75rem 1rem;
        font-size: 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
    }
    
    .stTextArea > div > div > textarea {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
        font-size: 1rem;
    }
    
    .stSlider > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    .result-container {
        animation: fadeIn 0.8s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .stat-box {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        border: 1px solid #f0f0f0;
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        color: #666;
        font-size: 0.9rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
    }
    
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    .status-online {
        background: #d1fae5;
        color: #065f46;
    }
    
    .status-offline {
        background: #fee2e2;
        color: #991b1b;
    }
</style>
""", unsafe_allow_html=True)

# Header Section
st.markdown("""
<div class="main-header">
    <h1>🎨 AI Advertisement Designer Pro</h1>
    <p>Transform your product images into professional, eye-catching advertisements using advanced AI technology</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if 'generation_count' not in st.session_state:
    st.session_state.generation_count = 0
if 'last_generated_image' not in st.session_state:
    st.session_state.last_generated_image = None

# Sidebar for API Configuration
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    
    st.markdown("### 🔗 API Settings")
    API_URL = st.text_input(
        "API Endpoint URL",
        value="https://herman-nonmodificative-krysta.ngrok-free.dev",
        help="Enter the URL of your AI model API endpoint"
    )
    
    # Test connection button
    if st.button("🔍 Test Connection", use_container_width=True):
        try:
            with st.spinner("Testing connection..."):
                response = requests.get(f"{API_URL}/health", timeout=5)
                if response.status_code == 200:
                    health_data = response.json()
                    st.success("✅ API is online!")
                    st.json(health_data)
                else:
                    st.error(f"❌ API returned status code: {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to API")
        except requests.exceptions.Timeout:
            st.error("⏱️ Connection timeout")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    st.markdown("---")
    st.markdown("### 📊 Model Info")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-value">768px</div>
            <div class="stat-label">Output Size</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-value">SD</div>
            <div class="stat-label">Model Type</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📈 Quick Stats")
    
    st.markdown(f"""
    <div class="stat-box">
        <div class="stat-value">{st.session_state.generation_count}</div>
        <div class="stat-label">Ads Generated</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.info("""
    - Use clear, high-quality product images
    - Be descriptive in your prompts
    - Adjust strength for more/less creativity
    - Use negative prompts to exclude unwanted elements
    """)

# Main Content Area
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📤 Upload Product Image")
    
    # File uploader with custom styling
    uploaded_file = st.file_uploader(
        "",
        type=["jpg", "png", "jpeg"],
        help="Upload a clear image of your product",
        label_visibility="collapsed"
    )
    
    if uploaded_file:
        # Display uploaded image
        image = Image.open(uploaded_file)
        st.image(
            image,
            caption="Uploaded Product Image",
            use_column_width=True
        )
        
        # Image info
        col_img1, col_img2 = st.columns(2)
        with col_img1:
            st.caption(f"📐 Size: {image.size[0]}×{image.size[1]}")
        with col_img2:
            st.caption(f"🎯 Format: {image.format}")
    
    st.markdown("### 🎯 Generation Parameters")
    
    # Parameters in a nice card layout
    st.markdown('<div class="parameter-card">', unsafe_allow_html=True)
    
    prompt = st.text_area(
        "**Positive Prompt**",
        value="professional advertising product photo, studio lighting, clean background, high quality, detailed",
        height=100,
        help="Describe what you want the AI to create"
    )
    
    negative_prompt = st.text_input(
        "**Negative Prompt**",
        value="bad quality, blurry, watermark, text, distorted",
        help="Specify what to avoid in the generated image"
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Advanced Parameters
    with st.expander("⚙️ Advanced Settings", expanded=False):
        col_params1, col_params2, col_params3 = st.columns(3)
        
        with col_params1:
            steps = st.slider(
                "**Inference Steps**",
                min_value=20,
                max_value=60,
                value=40,
                help="More steps = better quality but slower"
            )
        
        with col_params2:
            strength = st.slider(
                "**Strength**",
                min_value=0.3,
                max_value=1.0,
                value=0.75,
                step=0.05,
                help="How much to transform the original image"
            )
        
        with col_params3:
            scale = st.slider(
                "**Guidance Scale**",
                min_value=1.0,
                max_value=12.0,
                value=8.0,
                step=0.5,
                help="How closely to follow the prompt"
            )

with col2:
    st.markdown("### 🚀 Generate Advertisement")
    
    if uploaded_file:
        # Generate button with loading state
        if st.button("✨ Generate AI Advertisement", use_container_width=True):
            with st.spinner("""
            🎨 **Creating your advertisement...** 
            
            This usually takes 30-60 seconds. The AI is:
            1. 📸 Analyzing your product image
            2. 🧠 Understanding the prompt
            3. 🎨 Generating creative variations
            4. ✨ Applying professional ad styling
            """):
                
                # Progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    # Prepare the image file
                    uploaded_file.seek(0)  # Reset file pointer
                    
                    # Prepare the request data
                    files = {
                        "image": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
                    }
                    
                    data = {
                        "prompt": prompt,
                        "negative_prompt": negative_prompt,
                        "steps": str(steps),
                        "strength": str(strength),
                        "scale": str(scale),
                        "size": "768"
                    }
                    
                    status_text.text("📡 Sending request to API...")
                    progress_bar.progress(20)
                    
                    # Make API call - الـ endpoint الصح هو /generate_image
                    response = requests.post(
                        f"{API_URL}/generate_image",
                        data=data,
                        files=files,
                        timeout=180  # 3 minutes timeout
                    )
                    
                    status_text.text("⏳ Processing image...")
                    progress_bar.progress(80)
                    
                    if response.status_code == 200:
                        progress_bar.progress(100)
                        status_text.empty()
                        progress_bar.empty()
                        
                        st.success("✅ **Advertisement generated successfully!**")
                        
                        # Update generation count
                        st.session_state.generation_count += 1
                        
                        result_data = response.json()
                        
                        # Display result
                        st.markdown('<div class="result-container">', unsafe_allow_html=True)
                        
                        # استقبال الصورة من base64
                        try:
                            if "image_base64" in result_data:
                                # فك تشفير الصورة من base64
                                img_data = base64.b64decode(result_data["image_base64"])
                                result_image = Image.open(BytesIO(img_data))
                                st.session_state.last_generated_image = result_image
                                
                                # عرض الصورة
                                st.image(
                                    result_image,
                                    caption="🎨 AI-Generated Advertisement",
                                    use_column_width=True
                                )
                                
                                # زر التحميل
                                buffered = BytesIO()
                                result_image.save(buffered, format="PNG")
                                
                                st.download_button(
                                    label="📥 Download Advertisement",
                                    data=buffered.getvalue(),
                                    file_name=f"ai_ad_{int(time.time())}.png",
                                    mime="image/png",
                                    use_container_width=True
                                )
                            else:
                                st.error("❌ No image data received from API")
                                st.json(result_data)
                            
                        except Exception as e:
                            st.error(f"❌ Could not process image: {str(e)}")
                            st.json(result_data)
                            
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Show generation details
                        with st.expander("📋 Generation Details", expanded=True):
                            details_col1, details_col2 = st.columns(2)
                            with details_col1:
                                st.metric("Inference Steps", steps)
                                st.metric("Guidance Scale", scale)
                            with details_col2:
                                st.metric("Strength", strength)
                                st.metric("Image Size", "768×768px")
                        
                    else:
                        progress_bar.empty()
                        status_text.empty()
                        st.error(f"❌ **API Error (Status {response.status_code}):**")
                        try:
                            error_data = response.json()
                            st.json(error_data)
                        except:
                            st.code(response.text)
                        
                except requests.exceptions.ConnectionError:
                    progress_bar.empty()
                    status_text.empty()
                    st.error("""
                    🔌 **Connection Error:** 
                    
                    Could not connect to the API server. Please:
                    - Check if the API URL is correct
                    - Make sure the FastAPI server is running
                    - Verify ngrok tunnel is active
                    """)
                    
                except requests.exceptions.Timeout:
                    progress_bar.empty()
                    status_text.empty()
                    st.error("⏱️ **Timeout Error:** Request took too long. The server might be processing, please check result.png manually.")
                    
                except Exception as e:
                    progress_bar.empty()
                    status_text.empty()
                    st.error(f"⚠️ **Unexpected Error:** {str(e)}")
                    st.exception(e)
    
    else:
        # Show upload prompt
        st.markdown("""
        <div class="upload-box">
            <div style="font-size: 4rem; margin-bottom: 1rem;">📤</div>
            <h3 style="color: #667eea; margin-bottom: 0.5rem;">Upload a Product Image</h3>
            <p style="color: #666; margin-bottom: 1rem;">← Select an image from the left panel</p>
            <p style="color: #999; font-size: 0.9rem;">Supported formats: JPG, PNG, JPEG</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Show last generated image if exists
    if st.session_state.last_generated_image is not None:
        st.markdown("---")
        st.markdown("### 🖼️ Last Generated Image")
        st.image(
            st.session_state.last_generated_image,
            caption="Previous generation",
            use_column_width=True
        )

# Footer
st.markdown("---")
footer_cols = st.columns([2, 1, 1])
with footer_cols[0]:
    st.caption("🎨 **AI Advertisement Designer Pro** • Transform ordinary products into extraordinary advertisements")
with footer_cols[1]:
    st.caption("Powered by Stable Diffusion")
with footer_cols[2]:
    st.caption("© 2024 All rights reserved")
