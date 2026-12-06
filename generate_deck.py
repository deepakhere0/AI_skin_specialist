"""
Generate a PowerPoint Presentation (.pptx) for AI Skin Specialist
"""

import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 Widescreen standard
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Color Palette: Deep Modern Tech + Medical Blue & Teal Accents
    BG_DARK = RGBColor(15, 23, 42)       # #0f172a Deep Slate Navy
    BG_LIGHT = RGBColor(248, 250, 252)   # #f8fafc Clean Light Slate
    CARD_BG = RGBColor(255, 255, 255)    # #ffffff Pure White
    CARD_DARK_BG = RGBColor(30, 41, 59)  # #1e293b Slate Card
    TEXT_PRIMARY = RGBColor(15, 23, 42)  # #0f172a Dark text
    TEXT_SECONDARY = RGBColor(71, 85, 105) # #475569 Muted slate
    TEXT_LIGHT = RGBColor(241, 245, 249) # #f1f5f9
    TEXT_MUTED_LIGHT = RGBColor(148, 163, 184) # #94a3b8
    
    PRIMARY_BLUE = RGBColor(37, 99, 235)  # #2563eb Royal Blue
    ACCENT_CYAN = RGBColor(14, 165, 233)  # #0ea5e9 Vibrant Cyan
    ACCENT_TEAL = RGBColor(13, 148, 136)  # #0d9488 Medical Teal
    ACCENT_PURPLE = RGBColor(124, 58, 237) # #7c3aed Purple
    ACCENT_EMERALD = RGBColor(16, 185, 129) # #10b981 Emerald
    BORDER_LIGHT = RGBColor(226, 232, 240) # #e2e8f0

    blank_layout = prs.slide_layouts[6] # Blank layout

    # Helper: Add Header
    def add_header(slide, category, title, dark=False):
        # Category / Pill
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.7), Inches(0.4))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_CYAN if dark else PRIMARY_BLUE
        
        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_LIGHT if dark else TEXT_PRIMARY

    # Helper: Set Slide Background
    def set_slide_background(slide, color):
        bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg_shape.fill.solid()
        bg_shape.fill.fore_color.rgb = color
        bg_shape.line.fill.background()
        return bg_shape

    # Helper: Create Card
    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_LIGHT):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1)
        else:
            shape.line.fill.background()
        return shape

    # =========================================================================
    # SLIDE 1: Title Slide (Dark Theme)
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1, BG_DARK)
    
    # Title badge
    badge = add_card(slide1, Inches(0.8), Inches(1.2), Inches(3.2), Inches(0.45), bg_color=RGBColor(30, 58, 138), border_color=RGBColor(59, 130, 246))
    badge_tf = badge.text_frame
    badge_tf.margin_top = Inches(0.08)
    badge_p = badge_tf.paragraphs[0]
    badge_p.alignment = PP_ALIGN.CENTER
    badge_p.text = "✦ MULTIMODAL HEALTHCARE AI"
    badge_p.font.size = Pt(11)
    badge_p.font.bold = True
    badge_p.font.color.rgb = RGBColor(191, 219, 254)

    # Main Title
    t_box = slide1.shapes.add_textbox(Inches(0.8), Inches(1.85), Inches(11.7), Inches(2.2))
    tf1 = t_box.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "AI Skin Specialist"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(255, 255, 255)
    
    p2 = tf1.add_paragraph()
    p2.text = "Voice & Vision Multimodal Dermatological Consultation Assistant"
    p2.font.size = Pt(22)
    p2.font.color.rgb = ACCENT_CYAN
    p2.space_before = Pt(8)

    p3 = tf1.add_paragraph()
    p3.text = "Empowering preliminary triage with real-time Groq Whisper STT, Qwen Multimodal Vision LLM, and Deepgram Aura-2 Voice Synthesis."
    p3.font.size = Pt(14)
    p3.font.color.rgb = TEXT_MUTED_LIGHT
    p3.space_before = Pt(14)

    # Feature Pill Cards at Bottom
    features = [
        ("🎙️ Voice-to-Text", "Groq Whisper Large-v3\nSub-300ms ultra-fast transcription"),
        ("👁️ Vision AI Engine", "Groq Qwen 3.8 27B\nMultimodal clinical lesion assessment"),
        ("🔊 Voice Synthesis", "Deepgram Aura 2\nNatural empathetic doctor audio response"),
        ("⚡ Full-Duplex UI", "Gradio 6.25 + FastAPI\nInstant streaming interactive web interface")
    ]
    card_w = Inches(2.75)
    gap = Inches(0.24)
    start_x = Inches(0.8)
    for i, (title, desc) in enumerate(features):
        x = start_x + i * (card_w + gap)
        c = add_card(slide1, x, Inches(4.7), card_w, Inches(2.1), bg_color=CARD_DARK_BG, border_color=RGBColor(51, 65, 85))
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.2)
        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = RGBColor(255, 255, 255)
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11.5)
        p_d.font.color.rgb = TEXT_MUTED_LIGHT
        p_d.space_before = Pt(6)

    # =========================================================================
    # SLIDE 2: Problem & Clinical Opportunity (Light Theme)
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2, BG_LIGHT)
    add_header(slide2, "Background & Motivation", "The Dermatology Access Gap & Healthcare Challenge")

    probs = [
        ("⏳ Long Consultation Wait Times", "Average wait time to see a certified dermatologist exceeds 35-45 days globally, leading to anxiety and disease progression.", PRIMARY_BLUE),
        ("❓ Skincare Misinformation", "Patients rely heavily on unverified internet search results, causing improper self-treatment, damaged skin barriers, and worsened conditions.", RGBColor(225, 29, 72)),
        ("🌍 Rural & Remote Inaccessibility", "Over 70% of dermatologists practice in metropolitan tier-1 cities, leaving rural and suburban populations without timely visual skin triage.", ACCENT_PURPLE),
        ("💡 The AI Skin Specialist Solution", "An immediate, multimodal AI assistant combining patient voice queries with high-res photos to produce structured, safe preliminary guidance in seconds.", ACCENT_TEAL)
    ]
    
    for i, (title, desc, accent) in enumerate(probs):
        col = i % 2
        row = i // 2
        x = Inches(0.8) + col * Inches(5.95)
        y = Inches(1.8) + row * Inches(2.55)
        
        card = add_card(slide2, x, y, Inches(5.75), Inches(2.35), bg_color=CARD_BG, border_color=BORDER_LIGHT)
        
        # Accent top bar
        bar = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(5.75), Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent
        bar.line.fill.background()
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3)
        tf.margin_top = Inches(0.25)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = TEXT_PRIMARY
        
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(12)
        pd.font.color.rgb = TEXT_SECONDARY
        pd.space_before = Pt(8)

    # =========================================================================
    # SLIDE 3: Technical Architecture (The Requested Visual Slide!)
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3, BG_LIGHT)
    add_header(slide3, "System Architecture", "End-to-End Multimodal Technical Pipeline")

    # Architecture Image placement
    img_path = Path("assets/architecture_diagram.jpg")
    if img_path.exists():
        slide3.shapes.add_picture(str(img_path), Inches(0.8), Inches(1.75), Inches(7.5), Inches(4.2))
    
    # Architecture Side Explanatory Cards
    phases = [
        ("Phase 1: Vision & LLM Analysis", "• Groq LPU with Qwen 3.8 27B\n• Joint reasoning over visual pixels & voice query\n• Generates structured 5-point clinical guidance", PRIMARY_BLUE),
        ("Phase 2: Voice Synthesis (TTS)", "• Deepgram Aura 2 ('aura-2-thalia-en')\n• Streaming MP3 audio generation\n• Empathetic, human-like verbal explanation", ACCENT_TEAL),
        ("Phase 3: Voice Ingestion (STT)", "• Groq Whisper Large-v3 engine\n• Sub-second voice-to-text transcription\n• Accurate medical term recognition", ACCENT_PURPLE),
        ("Phase 4: Full-Duplex UI", "• Gradio 6.25 + Stitch Design System\n• Live mic & camera uploads with FastAPI backend\n• Synchronized text & audio output player", RGBColor(234, 88, 12))
    ]
    
    py = Inches(1.75)
    for title, desc, accent in phases:
        c = add_card(slide3, Inches(8.5), py, Inches(4.03), Inches(1.22), bg_color=CARD_BG, border_color=BORDER_LIGHT)
        # Left accent stripe
        stripe = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.5), py, Inches(0.08), Inches(1.22))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = accent
        stripe.line.fill.background()
        
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.1)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = TEXT_PRIMARY
        
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = TEXT_SECONDARY
        pd.space_before = Pt(3)
        py += Inches(1.3)

    # Footnote
    fn = slide3.shapes.add_textbox(Inches(0.8), Inches(6.15), Inches(7.5), Inches(0.8))
    fn_tf = fn.text_frame
    fn_p = fn_tf.paragraphs[0]
    fn_p.text = "⚡ Real-time LPU Inference Pipeline: Delivers complete diagnostic triage & spoken audio response in under 2 seconds."
    fn_p.font.size = Pt(11)
    fn_p.font.bold = True
    fn_p.font.color.rgb = PRIMARY_BLUE

    # =========================================================================
    # SLIDE 4: Deep Dive: Multimodal Vision & Clinical Intelligence
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4, BG_LIGHT)
    add_header(slide4, "Core Intelligence", "Groq Multimodal Vision & Clinical Reasoning Engine")

    # Left Card: Vision Preprocessing & Model
    c_left = add_card(slide4, Inches(0.8), Inches(1.8), Inches(5.75), Inches(5.1), bg_color=CARD_BG, border_color=BORDER_LIGHT)
    tf_l = c_left.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0.3)
    tf_l.margin_top = Inches(0.3)
    
    p = tf_l.paragraphs[0]
    p.text = "Multimodal Image & Reasoning Pipeline"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    
    items_left = [
        ("Resolution Optimization", "Images are converted to RGB, scaled to 512x512 thumbnail, and base64 encoded to ensure rapid transmission and minimal API latency."),
        ("Groq Qwen 3.8-27B LPU Engine", "Leverages Groq's Language Processing Unit (LPU) architecture to achieve lightning-fast multimodal reasoning at ~300+ tokens/sec."),
        ("Chain-of-Thought Scratchpad", "The model uses an internal reasoning scratchpad to evaluate visual skin characteristics (texture, color, lesions, borders) before formulating clinical output."),
        ("Structured Tag Extraction", "Strict <FINAL_RESPONSE> tag parsing isolates the final clean medical summary, stripping away chain-of-thought scratchpad text automatically.")
    ]
    for h, b in items_left:
        ph = tf_l.add_paragraph()
        ph.text = f"• {h}: "
        ph.font.size = Pt(12)
        ph.font.bold = True
        ph.font.color.rgb = TEXT_PRIMARY
        ph.space_before = Pt(8)
        
        pb = tf_l.add_paragraph()
        pb.text = f"  {b}"
        pb.font.size = Pt(11)
        pb.font.color.rgb = TEXT_SECONDARY

    # Right Card: 5-Part Clinical Output Framework
    c_right = add_card(slide4, Inches(6.78), Inches(1.8), Inches(5.75), Inches(5.1), bg_color=CARD_BG, border_color=BORDER_LIGHT)
    tf_r = c_right.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0.3)
    tf_r.margin_top = Inches(0.3)
    
    p = tf_r.paragraphs[0]
    p.text = "Strict 5-Section Clinical Guidance Framework"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_TEAL

    framework = [
        ("1. Disclaimer", "Explicit notice that AI is for educational triage, not a formal diagnosis."),
        ("2. Observation", "Detailed anatomical & visual breakdown of visible redness, bumps, or dry patches."),
        ("3. Treatment Plan", "Active ingredient recommendations (e.g., Salicylic Acid, Niacinamide, Ceramides) with scientific rationale."),
        ("4. Daily Routine", "Step-by-step Morning/Evening regimen (Cleanse -> Treat -> Moisturize -> SPF)."),
        ("5. Things to Avoid & Warnings", "Contraindications (scrubbing, popping) and urgent red-flag triggers to visit a dermatologist.")
    ]
    for h, b in framework:
        ph = tf_r.add_paragraph()
        ph.text = f"{h}"
        ph.font.size = Pt(12)
        ph.font.bold = True
        ph.font.color.rgb = PRIMARY_BLUE
        ph.space_before = Pt(8)
        
        pb = tf_r.add_paragraph()
        pb.text = f"{b}"
        pb.font.size = Pt(11)
        pb.font.color.rgb = TEXT_SECONDARY

    # =========================================================================
    # SLIDE 5: Dual Voice Pipeline (STT & TTS)
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5, BG_LIGHT)
    add_header(slide5, "Conversational Voice Engine", "Real-Time Speech-to-Text & Text-to-Speech")

    # STT Column
    c_stt = add_card(slide5, Inches(0.8), Inches(1.8), Inches(5.75), Inches(5.1), bg_color=CARD_BG, border_color=BORDER_LIGHT)
    bar_stt = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.75), Inches(0.08))
    bar_stt.fill.solid()
    bar_stt.fill.fore_color.rgb = PRIMARY_BLUE
    bar_stt.line.fill.background()

    tf_stt = c_stt.text_frame
    tf_stt.word_wrap = True
    tf_stt.margin_left = Inches(0.3)
    tf_stt.margin_top = Inches(0.25)
    
    p = tf_stt.paragraphs[0]
    p.text = "🎙️ Speech-to-Text: Groq Whisper"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE

    stt_points = [
        ("Model", "Groq Whisper Large-v3 (`whisper-large-v3`)"),
        ("Latency", "Sub-300ms ultra-low transcription latency"),
        ("Acoustic Ingestion", "Handles microphone recording & WAV/MP3 uploads"),
        ("Medical Lexicon", "Accurately captures complex dermatological complaints ('erythema', 'cystic comedones', 'eczematous flare')"),
        ("Fallback Resilience", "Graceful fallback default query if no audio is recorded")
    ]
    for k, v in stt_points:
        pk = tf_stt.add_paragraph()
        pk.text = f"• {k}: "
        pk.font.size = Pt(12)
        pk.font.bold = True
        pk.font.color.rgb = TEXT_PRIMARY
        pk.space_before = Pt(9)
        pv = tf_stt.add_paragraph()
        pv.text = f"  {v}"
        pv.font.size = Pt(11)
        pv.font.color.rgb = TEXT_SECONDARY

    # TTS Column
    c_tts = add_card(slide5, Inches(6.78), Inches(1.8), Inches(5.75), Inches(5.1), bg_color=CARD_BG, border_color=BORDER_LIGHT)
    bar_tts = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.78), Inches(1.8), Inches(5.75), Inches(0.08))
    bar_tts.fill.solid()
    bar_tts.fill.fore_color.rgb = ACCENT_TEAL
    bar_tts.line.fill.background()

    tf_tts = c_tts.text_frame
    tf_tts.word_wrap = True
    tf_tts.margin_left = Inches(0.3)
    tf_tts.margin_top = Inches(0.25)
    
    p = tf_tts.paragraphs[0]
    p.text = "🔊 Text-to-Speech: Deepgram Aura 2"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_TEAL

    tts_points = [
        ("Model & Voice", "Deepgram Aura 2 (`aura-2-thalia-en`)"),
        ("Prosody & Tone", "Natural, empathetic, conversational clinician voice"),
        ("Format & Encoding", "Direct MP3 streaming buffer saved to temp file"),
        ("Audio Autoplay", "Synchronized in Gradio UI for immediate patient listening"),
        ("Cross-Platform Playback", "Integrated OS audio player support (`afplay`, `startfile`, `xdg-open`)")
    ]
    for k, v in tts_points:
        pk = tf_tts.add_paragraph()
        pk.text = f"• {k}: "
        pk.font.size = Pt(12)
        pk.font.bold = True
        pk.font.color.rgb = TEXT_PRIMARY
        pk.space_before = Pt(9)
        pv = tf_tts.add_paragraph()
        pv.text = f"  {v}"
        pv.font.size = Pt(11)
        pv.font.color.rgb = TEXT_SECONDARY

    # =========================================================================
    # SLIDE 6: UI/UX & Frontend Design System
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6, BG_LIGHT)
    add_header(slide6, "Interface & User Experience", "Modern Dual-Panel Clinical Dashboard")

    ui_cards = [
        ("🎨 Custom CSS Design System", "• Built with IBM Plex Sans typography\n• Clean slate & clinical blue palette\n• Crisp cards, elevation shadows & status tags\n• Responsive layout for mobile, tablet, and desktop", PRIMARY_BLUE),
        ("📥 Patient Intake Column", "• Dual input modalities: Microphone audio & File upload\n• High-resolution camera / webcam capture\n• Visual assessment tips for optimal photo lighting\n• One-click instant 'Analyze Concern' CTA", ACCENT_TEAL),
        ("📤 Doctor Consultation Column", "• Real-time speech transcript validation\n• 5-section formatted medical consultation guidance\n• Native HTML5 audio player with automatic voice playback\n• HIPAA-aligned privacy disclaimer footer", ACCENT_PURPLE),
        ("🚀 REST API & Standalone Frontend", "• Dual-mode architecture: Gradio UI + FastAPI backend\n• REST `/api/analyze` endpoint accepting multipart form data\n• Base64-encoded audio responses for external web/mobile apps\n• Ready for iOS/Android native integration", RGBColor(234, 88, 12))
    ]

    for i, (title, desc, accent) in enumerate(ui_cards):
        col = i % 2
        row = i // 2
        x = Inches(0.8) + col * Inches(5.95)
        y = Inches(1.8) + row * Inches(2.55)
        
        card = add_card(slide6, x, y, Inches(5.75), Inches(2.35), bg_color=CARD_BG, border_color=BORDER_LIGHT)
        
        # Left accent stripe
        stripe = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(0.08), Inches(2.35))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = accent
        stripe.line.fill.background()
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.2)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = TEXT_PRIMARY
        
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(11.5)
        pd.font.color.rgb = TEXT_SECONDARY
        pd.space_before = Pt(6)

    # =========================================================================
    # SLIDE 7: End-to-End User Flow & Live Demonstration
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7, BG_LIGHT)
    add_header(slide7, "Clinical Workflow", "Step-by-Step Patient Consultation Journey")

    steps = [
        ("Step 1: Record Symptoms", "Patient clicks microphone to describe symptoms: 'I noticed this red rash spreading on my forehead with slight burning.'", "01"),
        ("Step 2: Upload Skin Image", "Patient uploads high-res photo or captures affected area using device webcam under clear lighting.", "02"),
        ("Step 3: Multimodal Triage", "Groq Whisper transcribes voice; Groq Qwen Vision analyzes visual features and cross-references symptom notes.", "03"),
        ("Step 4: AI Voice Consultation", "Deepgram generates empathetic speech while structured clinical routine and avoidance guidelines appear on screen.", "04")
    ]

    card_w = Inches(2.75)
    gap = Inches(0.24)
    for i, (title, desc, num) in enumerate(steps):
        x = Inches(0.8) + i * (card_w + gap)
        c = add_card(slide7, x, Inches(1.8), card_w, Inches(4.8), bg_color=CARD_BG, border_color=BORDER_LIGHT)
        
        # Number badge
        nb = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x + Inches(0.2), Inches(2.0), Inches(0.6), Inches(0.6))
        nb.fill.solid()
        nb.fill.fore_color.rgb = PRIMARY_BLUE
        nb.line.fill.background()
        nb_tf = nb.text_frame
        nb_tf.margin_top = Inches(0.08)
        nb_p = nb_tf.paragraphs[0]
        nb_p.alignment = PP_ALIGN.CENTER
        nb_p.text = num
        nb_p.font.size = Pt(13)
        nb_p.font.bold = True
        nb_p.font.color.rgb = RGBColor(255, 255, 255)

        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.9)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = TEXT_PRIMARY
        
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(11.5)
        pd.font.color.rgb = TEXT_SECONDARY
        pd.space_before = Pt(10)

    # =========================================================================
    # SLIDE 8: Medical Safety, Ethics & Privacy
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8, BG_LIGHT)
    add_header(slide8, "Safety & Governance", "Clinical Guardrails & Privacy Assurance")

    safety_cards = [
        ("🛡️ Non-Diagnostic Guardrails", "The system enforces clear educational boundaries. The AI explicitly disclaims diagnostic authority and advises in-person clinical verification.", PRIMARY_BLUE),
        ("🚨 Red-Flag Triage Detection", "Prompts instruct the vision LLM to flag acute risks (e.g., asymmetrical dark moles, rapid ulceration, fever) for immediate emergency dermatology referral.", RGBColor(225, 29, 72)),
        ("🔒 Ephemeral & Private Data", "Patient images and audio streams are processed in memory and temporary sandboxes, eliminating persistent patient record vulnerabilities.", ACCENT_TEAL),
        ("⚖️ Ethical Healthcare AI Standards", "Designed to supplement — never replace — certified medical professionals, serving as an accessible first-step triage and education tool.", ACCENT_PURPLE)
    ]

    for i, (title, desc, accent) in enumerate(safety_cards):
        col = i % 2
        row = i // 2
        x = Inches(0.8) + col * Inches(5.95)
        y = Inches(1.8) + row * Inches(2.55)
        
        card = add_card(slide8, x, y, Inches(5.75), Inches(2.35), bg_color=CARD_BG, border_color=BORDER_LIGHT)
        
        # Accent top bar
        bar = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(5.75), Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent
        bar.line.fill.background()
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3)
        tf.margin_top = Inches(0.25)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = TEXT_PRIMARY
        
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(12)
        pd.font.color.rgb = TEXT_SECONDARY
        pd.space_before = Pt(8)

    # =========================================================================
    # SLIDE 9: Technology Stack & Cloud Deployment
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide9, BG_LIGHT)
    add_header(slide9, "Infrastructure & Cloud", "Modern Production Technology Stack")

    stack_rows = [
        ("Speech-to-Text (STT)", "Groq Whisper Large-v3", "High-accuracy acoustic transcription with sub-second LPU speed"),
        ("Vision & Reasoning", "Groq Qwen 3.8-27B Vision", "Multimodal high-throughput image comprehension & clinical logic"),
        ("Text-to-Speech (TTS)", "Deepgram Aura 2 Thalia", "Low-latency (<250ms TTFB) natural human audio synthesis"),
        ("Application Backend", "FastAPI + Uvicorn", "Asynchronous REST API + CORS middleware for web & mobile integration"),
        ("UI Framework", "Gradio 6.25", "Rapid interactive clinical interface with responsive custom CSS"),
        ("Package & Runtime", "Python 3.11 + Astral uv", "Ultra-fast dependency resolution and deterministic lockfile builds"),
        ("Cloud PaaS Hosting", "Render Cloud (Singapore)", "Automated Git CI/CD deployments with environment secrets management")
    ]

    # Create Table
    rows = len(stack_rows) + 1
    cols = 3
    table_shape = slide9.shapes.add_table(rows, cols, Inches(0.8), Inches(1.8), Inches(11.7), Inches(4.8))
    tbl = table_shape.table
    tbl.columns[0].width = Inches(3.0)
    tbl.columns[1].width = Inches(3.5)
    tbl.columns[2].width = Inches(5.2)

    headers = ["Layer / Component", "Technology / Model", "Role & Key Advantage"]
    for col_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY_BLUE
        tf = cell.text_frame
        tf.margin_left = Inches(0.15)
        p = tf.paragraphs[0]
        p.text = h_text
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

    for row_idx, (layer, tech, role) in enumerate(stack_rows):
        row_num = row_idx + 1
        bg = RGBColor(241, 245, 249) if row_idx % 2 == 1 else RGBColor(255, 255, 255)
        for col_idx, text in enumerate([layer, tech, role]):
            cell = tbl.cell(row_num, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            tf = cell.text_frame
            tf.margin_left = Inches(0.15)
            p = tf.paragraphs[0]
            p.text = text
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_PRIMARY if col_idx < 2 else TEXT_SECONDARY
            if col_idx == 0:
                p.font.bold = True

    # =========================================================================
    # SLIDE 10: Future Roadmap & Scalability
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide10, BG_LIGHT)
    add_header(slide10, "Strategic Vision", "Future Enhancements & Scalability Roadmap")

    milestones = [
        ("🌐 Multilingual Voice AI", "Expand voice consultation to 20+ languages with regional accents for global non-English speaking patient accessibility."),
        ("🔬 Dermoscopy Fine-Tuning", "Integrate ISIC archive datasets to specialize vision models in dermoscopic lesion feature analysis and melanoma scoring."),
        ("📈 Longitudinal Skin Tracking", "Enable secure session history to monitor healing progress of acne, eczema, or psoriasis over weekly intervals."),
        ("🏥 Teledermatology Handoff", "Automated export of consultation summaries into FHIR/EHR formats for direct review by licensed dermatologists.")
    ]

    for i, (title, desc) in enumerate(milestones):
        y = Inches(1.8) + i * Inches(1.28)
        card = add_card(slide10, Inches(0.8), y, Inches(11.7), Inches(1.15), bg_color=CARD_BG, border_color=BORDER_LIGHT)
        
        # Quarter pill
        pill = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), y + Inches(0.25), Inches(1.2), Inches(0.65))
        pill.fill.solid()
        pill.fill.fore_color.rgb = PRIMARY_BLUE
        pill.line.fill.background()
        ptf = pill.text_frame
        ptf.margin_top = Inches(0.12)
        pp = ptf.paragraphs[0]
        pp.alignment = PP_ALIGN.CENTER
        pp.text = f"Q{i+1}"
        pp.font.size = Pt(13)
        pp.font.bold = True
        pp.font.color.rgb = RGBColor(255, 255, 255)

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(1.6)
        tf.margin_top = Inches(0.18)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = TEXT_PRIMARY
        
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(11.5)
        pd.font.color.rgb = TEXT_SECONDARY
        pd.space_before = Pt(3)

    # =========================================================================
    # SLIDE 11: Summary & Conclusion (Dark Theme)
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide11, BG_DARK)
    
    # Title
    t_box = slide11.shapes.add_textbox(Inches(0.8), Inches(1.0), Inches(11.7), Inches(1.5))
    tf_c = t_box.text_frame
    tf_c.word_wrap = True
    p = tf_c.paragraphs[0]
    p.text = "Transforming Preliminary Dermatology with Multimodal AI"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    pd = tf_c.add_paragraph()
    pd.text = "Fast, compassionate, and accessible voice-first skincare guidance powered by next-generation LPUs."
    pd.font.size = Pt(16)
    pd.font.color.rgb = ACCENT_CYAN
    pd.space_before = Pt(6)

    # Key Metrics Cards
    metrics = [
        ("< 2s", "End-to-End Latency", "From voice input to spoken AI guidance"),
        ("100%", "Hands-Free Voice", "Seamless STT + TTS multimodal pipeline"),
        ("5-Part", "Clinical Structure", "Disclaimer, Observation, Plan, Routine, Warnings"),
        ("24/7", "Immediate Triage", "Instant, reliable educational accessibility")
    ]
    
    card_w = Inches(2.75)
    gap = Inches(0.24)
    for i, (val, title, sub) in enumerate(metrics):
        x = Inches(0.8) + i * (card_w + gap)
        c = add_card(slide11, x, Inches(2.8), card_w, Inches(2.0), bg_color=CARD_DARK_BG, border_color=RGBColor(51, 65, 85))
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.2)
        
        pv = tf.paragraphs[0]
        pv.text = val
        pv.font.size = Pt(28)
        pv.font.bold = True
        pv.font.color.rgb = ACCENT_CYAN
        
        pt = tf.add_paragraph()
        pt.text = title
        pt.font.size = Pt(13)
        pt.font.bold = True
        pt.font.color.rgb = RGBColor(255, 255, 255)
        pt.space_before = Pt(4)
        
        ps = tf.add_paragraph()
        ps.text = sub
        ps.font.size = Pt(10.5)
        ps.font.color.rgb = TEXT_MUTED_LIGHT
        ps.space_before = Pt(2)

    # Demo Link & Repo Card
    demo_card = add_card(slide11, Inches(0.8), Inches(5.1), Inches(11.7), Inches(1.6), bg_color=RGBColor(30, 58, 138), border_color=RGBColor(59, 130, 246))
    tf_d = demo_card.text_frame
    tf_d.word_wrap = True
    tf_d.margin_left = Inches(0.3)
    tf_d.margin_top = Inches(0.2)
    
    p = tf_d.paragraphs[0]
    p.text = "🚀 Live Demo & Project Repository"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    pl = tf_d.add_paragraph()
    pl.text = "• Live Web Application: https://ai-skin-specialist-he3a.onrender.com\n• GitHub Repository: https://github.com/deepakhere0/AI_skin_specialist"
    pl.font.size = Pt(13)
    pl.font.color.rgb = RGBColor(219, 234, 254)
    pl.space_before = Pt(4)

    # Save Presentation
    output_filename = "AI_Skin_Specialist_Presentation.pptx"
    prs.save(output_filename)
    print(f"Presentation successfully created and saved to {output_filename}")

if __name__ == "__main__":
    create_presentation()
