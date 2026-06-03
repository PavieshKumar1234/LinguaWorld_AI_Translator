import streamlit as st
from googletrans import Translator, LANGUAGES
from gtts import gTTS
import speech_recognition as sr
import os
import time

# --- 1. GLOBAL PAGE CONFIGURATION ---
st.set_page_config(
    page_title="LinguaWorld AI - Advanced Neural Translator",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. INITIALIZE SESSION STATES ---
if 'intro_done' not in st.session_state:
    st.session_state.intro_done = False
if 'theme_color' not in st.session_state:
    st.session_state.theme_color = "#10b981"  # Premium Quantum Emerald Accent
if 'base_font_size' not in st.session_state:
    st.session_state.base_font_size = 16 # Default base font size in pixels
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = True

# --- 3. DYNAMIC ULTRA-HIGH CONTRAST THEME GENERATOR ---
bg_image_url = "https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=2072&auto=format&fit=crop"

if st.session_state.dark_mode:
    bg_overlay = "rgba(4, 7, 18, 0.70), rgba(4, 7, 18, 0.85)"
    card_bg = "rgba(11, 18, 36, 0.82)"
    text_color = "#ffffff"
    border_color = "rgba(255, 255, 255, 0.18)"
    title_start_color = "#ffffff"
    label_text_color = "#cbd5e1"
    textarea_bg = "#0f172a"
    textarea_text = "#ffffff"
else:
    bg_overlay = "rgba(248, 250, 252, 0.55), rgba(255, 255, 255, 0.75)"
    card_bg = "rgba(255, 255, 255, 0.95)"
    text_color = "#0f172a"
    border_color = "rgba(15, 23, 42, 0.25)"
    title_start_color = "#0f172a"
    label_text_color = "#1e293b"
    textarea_bg = "#ffffff"
    textarea_text = "#000000"

app_background = f"linear-gradient({bg_overlay}), url('{bg_image_url}')"

custom_styles = f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');
    
    html, body, .stApp {{
        font-size: {st.session_state.base_font_size}px !important;
        background-image: {app_background} !important;
        background-size: cover !important;
        background-position: center !important;
        background-attachment: fixed !important;
        font-family: 'Inter', sans-serif !important;
        color: {text_color};
    }}
    
    [data-testid="block-container"] {{
        background: {card_bg};
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid {border_color};
        border-radius: 28px;
        padding: 3rem !important;
        box-shadow: 0 25px 55px rgba(0, 0, 0, 0.3);
        margin-top: 2rem;
        margin-bottom: 2rem;
    }}
    
    div[data-testid="stRadio"] > label p {{
        color: {st.session_state.theme_color} !important;
        font-weight: 900 !important;
        font-size: 1.15rem !important;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.5rem;
    }}
    
    div[data-testid="stRadio"] div[role="radiogroup"] p {{
        color: {text_color} !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
    }}
    
    .field-label {{
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-size: 0.95rem;
        color: {label_text_color};
        margin-bottom: 0.5rem;
    }}
    
    .stTextArea textarea {{
        color: {textarea_text} !important;
        background-color: {textarea_bg} !important;
        font-weight: 700 !important;
        font-size: 1.15rem !important;
        border: 2px solid {st.session_state.theme_color} !important;
        opacity: 1 !important;
        -webkit-text-fill-color: {textarea_text} !important;
    }}
    
    .stSelectbox div[data-baseweb="select"] {{
        color: {textarea_text} !important;
        background-color: {textarea_bg} !important;
        font-weight: 700 !important;
        border: 2px solid {st.session_state.theme_color} !important;
    }}
    
    div.stButton > button {{
        background: linear-gradient(135deg, {st.session_state.theme_color} 0%, #1e40af 100%);
        color: white !important;
        border: none;
        padding: 0.85rem 2.5rem;
        border-radius: 14px;
        font-weight: 900;
        font-size: 1.2rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.25);
        width: 100%;
        margin-top: 12px;
    }}
    
    div.stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 14px 30px rgba(0, 0, 0, 0.4);
    }}
</style>
"""
st.markdown(custom_styles, unsafe_allow_html=True)


# ==========================================
# PHASE 1: 3D PHOTOREALISTIC GEOGRAPHIC INTRO
# ==========================================
if not st.session_state.intro_done:
    intro_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        <style>
            body, html {{ margin: 0; padding: 0; width: 100%; height: 100%; overflow: hidden; background-color: #03050a; font-family: 'Inter', sans-serif; }}
            #canvas-container {{ position: absolute; width: 100%; height: 100%; top: 0; left: 0; }}
            #overlay-ui {{
                position: absolute; width: 100%; height: 100%; top: 0; left: 0;
                display: flex; flex-direction: column; justify-content: space-between; align-items: center;
                pointer-events: none; z-index: 10;
            }}
            .tagline {{
                color: #ffffff; font-size: 36px; font-weight: 900; letter-spacing: 6px;
                margin-top: 5%; text-transform: uppercase; opacity: 0;
                animation: fadeInOut 12s forwards; text-align: center;
                text-shadow: 0 4px 25px rgba(0,0,0,0.95);
            }}
            .sub-tagline {{
                color: {st.session_state.theme_color}; font-size: 16px; margin-top: 15px; letter-spacing: 5px; font-weight: 700;
            }}
            @keyframes fadeInOut {{
                0% {{ opacity: 0; transform: translateY(30px); }}
                10% {{ opacity: 1; transform: translateY(0); }}
                90% {{ opacity: 1; }}
                100% {{ opacity: 0; }}
            }}
        </style>
    </head>
    <body>
        <div id="canvas-container"></div>
        <div id="overlay-ui">
            <div class="tagline">
                One app connecting all world languages
                <div class="sub-tagline">LINGUAWORLD AI</div>
            </div>
        </div>
        <script>
            const container = document.getElementById('canvas-container');
            const scene = new THREE.Scene();
            const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 1000);
            const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
            renderer.setSize(window.innerWidth, window.innerHeight);
            container.appendChild(renderer.domElement);
            camera.position.z = 15;

            const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
            scene.add(ambientLight);
            const dirLight = new THREE.DirectionalLight(0xffffff, 1.4);
            dirLight.position.set(5, 3, 5);
            scene.add(dirLight);

            const earthGroup = new THREE.Group();
            scene.add(earthGroup);

            const textureLoader = new THREE.TextureLoader();
            const earthTexture = textureLoader.load('https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg');
            const globeGeo = new THREE.SphereGeometry(4.8, 64, 64);
            const globeMat = new THREE.MeshStandardMaterial({{ map: earthTexture, roughness: 0.6 }});
            const earthMesh = new THREE.Mesh(globeGeo, globeMat);
            
            earthMesh.rotation.y = -Math.PI / 2; 
            earthGroup.add(earthMesh);

            function getVector3(lat, lon, radius) {{
                const phi = (90 - lat) * (Math.PI / 180);
                const theta = (lon + 180) * (Math.PI / 180);
                return new THREE.Vector3(
                    -radius * Math.sin(phi) * Math.sin(theta), 
                    radius * Math.cos(phi), 
                    -radius * Math.sin(phi) * Math.cos(theta)
                );
            }}

            const nations = [
                {{ name: "Namaste", lat: 20.59, lon: 78.96, color: "#f59e0b" }},       
                {{ name: "Hello", lat: 37.09, lon: -95.71, color: "#10b981" }},        
                {{ name: "Bonjour", lat: 46.22, lon: 2.21, color: "#3b82f6" }},        
                {{ name: "Hola", lat: 40.46, lon: -3.74, color: "#ef4444" }},         
                {{ name: "Konnichiwa", lat: 36.20, lon: 138.25, color: "#ec4899" }},   
                {{ name: "Olá", lat: -14.23, lon: -51.92, color: "#22c55e" }},         
                {{ name: "Jambo", lat: -1.29, lon: 36.82, color: "#a855f7" }},         
                {{ name: "Sawubona", lat: -25.74, lon: 28.22, color: "#eab308" }}      
            ];

            nations.forEach(nation => {{
                const pos = getVector3(nation.lat, nation.lon, 4.82);
                const dotGeo = new THREE.SphereGeometry(0.1, 24, 24);
                const dotMat = new THREE.MeshStandardMaterial({{ color: nation.color, emissive: nation.color, emissiveIntensity: 4.0 }});
                const dotMesh = new THREE.Mesh(dotGeo, dotMat);
                dotMesh.position.copy(pos);
                earthGroup.add(dotMesh);

                const canvas = document.createElement('canvas');
                const ctx = canvas.getContext('2d');
                canvas.width = 256; canvas.height = 64;
                ctx.fillStyle = "rgba(5, 10, 20, 0.9)";
                ctx.roundRect ? ctx.roundRect(0, 0, 256, 64, 16) : ctx.fillRect(0, 0, 256, 64);
                ctx.fill();
                ctx.strokeStyle = nation.color; ctx.lineWidth = 3;
                ctx.roundRect ? ctx.strokeRect(0, 0, 256, 64, 16) : ctx.strokeRect(0, 0, 256, 64);
                ctx.font = "bold 26px Inter, sans-serif"; ctx.fillStyle = "#ffffff"; ctx.textAlign = "center";
                ctx.fillText(nation.name, 128, 42);

                const texture = new THREE.CanvasTexture(canvas);
                const spriteMat = new THREE.SpriteMaterial({{ map: texture, transparent: true }});
                const sprite = new THREE.Sprite(spriteMat);
                sprite.scale.set(1.6, 0.4, 1);
                sprite.position.copy(getVector3(nation.lat, nation.lon, 5.5));
                earthGroup.add(sprite);
            }});

            function animate() {{
                requestAnimationFrame(animate);
                earthGroup.rotation.y += 0.0085;
                renderer.render(scene, camera);
            }}
            animate();
        </script>
    </body>
    </html>
    """
    st.components.v1.html(intro_html, height=620, scrolling=False)
    time.sleep(12.5)
    st.session_state.intro_done = True
    st.rerun()


# ==========================================
# PHASE 2: APPLICATION RUNTIME PLATFORM
# ==========================================
else:
    with st.sidebar:
        st.markdown("<h2 style='text-align: center; font-weight:900;'>⚙️ Settings Panel</h2>", unsafe_allow_html=True)
        mode_text = "☀️ Switch to Light Theme" if st.session_state.dark_mode else "🌙 Switch to Dark Theme"
        if st.button(mode_text, use_container_width=True):
            st.session_state.dark_mode = not st.session_state.dark_mode
            st.rerun()
            
        colors = {"Quantum Emerald": "#10b981", "Neon Blue": "#3b82f6", "Aurora Pink": "#ec4899", "Cyber Amber": "#f59e0b"}
        chosen_color = st.selectbox("Brand Accent Palette", list(colors.keys()))
        if colors[chosen_color] != st.session_state.theme_color:
            st.session_state.theme_color = colors[chosen_color]
            st.rerun()
            
        # Font size adjustment slider
        new_font_size = st.slider("Global Font Size (px)", min_value=12, max_value=24, value=st.session_state.base_font_size)
        if new_font_size != st.session_state.base_font_size:
            st.session_state.base_font_size = new_font_size
            st.rerun()

    # --- NATIVE HIGH-CONTRAST HEADER TITLE VIEWPORT ---
    header_html = f"""
    <div style="display: flex; align-items: center; gap: 25px; margin-top: 10px; margin-bottom: 25px;">
        <div id="mini-globe-canvas" style="width: 120px; height: 120px;"></div>
        <div>
            <h1 style="font-family: 'Inter', sans-serif; font-weight: 900; background: linear-gradient(135deg, {title_start_color} 10%, {st.session_state.theme_color} 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 5rem; letter-spacing: -2px; margin: 0; line-height: 1.1;">LinguaWorld AI</h1>
            <div style="font-family: 'Inter', sans-serif; font-size: 1.35rem; letter-spacing: 3px; text-transform: uppercase; font-weight: 900; color: {st.session_state.theme_color}; margin-top: 6px;">One app connecting all world languages</div>
        </div>
    </div>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script>
        (function() {{
            const div = document.getElementById('mini-globe-canvas');
            if(!div) return;
            const scene = new THREE.Scene();
            const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
            camera.position.z = 9.5;
            const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
            renderer.setSize(120, 120);
            renderer.setClearColor(0x000000, 0); 
            div.appendChild(renderer.domElement);
            
            const ambient = new THREE.AmbientLight(0xffffff, 0.8);
            scene.add(ambient);
            const sun = new THREE.DirectionalLight(0xffffff, 1.2);
            sun.position.set(5,3,5);
            scene.add(sun);
            
            const geo = new THREE.SphereGeometry(3.5, 32, 32);
            const mat = new THREE.MeshStandardMaterial({{
                map: new THREE.TextureLoader().load('https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg'),
                roughness: 0.5
            }});
            const mesh = new THREE.Mesh(geo, mat);
            scene.add(mesh);
            
            function run() {{ requestAnimationFrame(run); mesh.rotation.y += 0.015; renderer.render(scene, camera); }}
            run();
        }})();
    </script>
    """
    st.components.v1.html(header_html, height=170, scrolling=False)

    translator = Translator()
    lang_map = {v.title(): k for k, v in LANGUAGES.items()}
    lang_list = sorted(list(lang_map.keys()))
    
    input_method = st.radio("Choose Input Modality:", ["Standard Keyboard Text", "Live Neural Voice Input"], horizontal=True)
    st.write("---")

    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("<div class='field-label'>Source Language Platform</div>", unsafe_allow_html=True)
        src_select = st.selectbox("From:", ["Detect Language"] + lang_list, label_visibility="collapsed", key="src")
        st.write("")
        
        text_to_translate = ""
        
        if input_method == "Live Neural Voice Input":
            st.markdown("<div class='field-label'>🎙️ Secure Framework Audio Input Receiver</div>", unsafe_allow_html=True)
            # Native verified recorder bypassing cross-origin framework obstacles completely
            audio_data = st.audio_input("Record phrases or song fragments directly:", label_visibility="collapsed")
            
            if audio_data:
                with st.spinner("🧠 Decoding audio waveform to text..."):
                    recognizer = sr.Recognizer()
                    try:
                        # Convert Streamlit's audio byte buffer into a readable AudioFile
                        with sr.AudioFile(audio_data) as source:
                            recorded_audio = recognizer.record(source)
                        
                        # Apply BCP-47 Mapping to accurately detect Hindi, Tamil, Spanish, etc.
                        bcp47_map = {
                            'hi': 'hi-IN', 'ta': 'ta-IN', 'te': 'te-IN', 'ml': 'ml-IN', 
                            'mr': 'mr-IN', 'bn': 'bn-IN', 'gu': 'gu-IN', 'kn': 'kn-IN', 
                            'en': 'en-US', 'es': 'es-ES', 'fr': 'fr-FR', 'de': 'de-DE', 
                            'ja': 'ja-JP', 'ko': 'ko-KR', 'it': 'it-IT', 'ru': 'ru-RU',
                            'pt': 'pt-BR', 'zh-cn': 'zh-CN', 'ar': 'ar-SA'
                        }
                        
                        js_bcp_code = 'en-US' 
                        if src_select != "Detect Language":
                            short_code = lang_map.get(src_select, 'en')
                            js_bcp_code = bcp47_map.get(short_code, short_code)
                            
                        # Perform Speech-To-Text API translation
                        text_to_translate = recognizer.recognize_google(recorded_audio, language=js_bcp_code)
                        st.success("✅ Voice successfully transcribed!")
                        
                    except sr.UnknownValueError:
                        st.error("⚠️ Could not isolate speech from the audio. Please try speaking clearer or closer to the mic.")
                    except sr.RequestError as e:
                        st.error(f"⚠️ Speech Recognition API unreachable: {e}")
                    except Exception as e:
                        st.error(f"⚠️ Audio decoding error: {e}")
            
            st.write("")
            st.markdown("<div class='field-label'>Translation Input Text Field</div>", unsafe_allow_html=True)
            text_to_translate = st.text_area("Input Stream:", value=text_to_translate, placeholder="Speak into the microphone above, and text will appear here...", height=120, label_visibility="collapsed")
        else:
            st.markdown("<div class='field-label'>Enter Text Context</div>", unsafe_allow_html=True)
            text_to_translate = st.text_area("Input Stream:", placeholder="Start typing context blocks to translate...", height=200, label_visibility="collapsed")

    with col2:
        st.markdown("<div class='field-label'>Target Language Destination</div>", unsafe_allow_html=True)
        tgt_select = st.selectbox("To:", lang_list, index=lang_list.index("Spanish") if "Spanish" in lang_list else 0, label_visibility="collapsed", key="tgt")
        
        st.write("")
        translate_trigger = st.button("✨ Translate Now")
        
        output_text = ""
        if translate_trigger:
            if text_to_translate.strip() != "":
                with st.spinner("Processing deep translation vectors..."):
                    try:
                        src_code = 'auto' if src_select == "Detect Language" else lang_map[src_select]
                        tgt_code = lang_map[tgt_select]
                        val = translator.translate(text_to_translate, src=src_code, dest=tgt_code)
                        output_text = val.text
                    except Exception as err:
                        output_text = "Translation service timeout. Please verify network access rules."
            else:
                output_text = "⚠️ Input text buffer cannot be empty to execute translation."

        st.write("")
        st.markdown("<div class='field-label'>Computed Output Interpretation</div>", unsafe_allow_html=True)
        
        output_bg = "rgba(0, 0, 0, 0.2)" if st.session_state.dark_mode else "rgba(255, 255, 255, 1)"
        display_text = output_text if output_text else "Awaiting input... Click 'Translate Now' to process."
        opacity_level = "1.0" if output_text else "0.5"
        
        st.markdown(f"""
            <div style="background: {output_bg}; min-height:165px; max-height:165px; overflow-y:auto; padding:1.5rem; border-radius:14px; border: 2px solid {border_color}; color:{text_color}; word-wrap:break-word;">
                <p style="margin:0; font-size:1.25rem; line-height:1.6; font-weight:800; opacity:{opacity_level};">{display_text}</p>
            </div>
        """, unsafe_allow_html=True)
        
        if output_text and not output_text.startswith("⚠️") and "timeout" not in output_text.lower():
            st.write("")
            st.markdown(f"<div class='field-label'>🔊 Native Audio Playback Synthesis</div>", unsafe_allow_html=True)
            try:
                target_code = lang_map[tgt_select]
                tts = gTTS(text=output_text, lang=target_code, slow=False)
                audio_file_path = "voice_output.mp3"
                tts.save(audio_file_path)
                
                with open(audio_file_path, "rb") as audio_file:
                    st.audio(audio_file.read(), format="audio/mp3")
            except Exception as tts_err:
                st.info("The requested language's accent blueprint does not support text-to-speech conversion currently.")
