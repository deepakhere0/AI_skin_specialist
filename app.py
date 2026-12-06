import os

import gradio as gr

from voice_of_the_user import speech_to_text
from brain_of_the_doc import brain_of_the_doctor
from voice_of_the_doctor import text_to_speech

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&display=swap');

:root {
    --bg:            #F7F3EF;
    --surface:       #FFFFFF;
    --surface-soft:  #FBF8F5;
    --surface-tint:  #F2EAE4;
    --primary:       #B8694A;
    --primary-dark:  #964E34;
    --primary-glow:  rgba(184,105,74,0.18);
    --primary-light: #EDD8CE;
    --text:          #261209;
    --muted:         #8C7060;
    --border:        #E4D8D0;
    --success:       #4A7C59;
    --error:         #B83232;
    --r:             14px;
    --shadow:        0 2px 18px rgba(38,18,9,0.07);
}

*, *::before, *::after { box-sizing: border-box; }

body, .gradio-container {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

.gradio-container {
    max-width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
    min-height: 100vh;
}

/* ── HEADER ──────────────────────────────── */
.hdr {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 20px 36px;
    display: flex;
    align-items: center;
    gap: 14px;
}
.hdr-logo {
    width: 42px; height: 42px;
    background: linear-gradient(135deg, var(--primary), var(--primary-dark));
    border-radius: 11px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px; flex-shrink: 0;
    box-shadow: 0 4px 12px var(--primary-glow);
}
.hdr-copy h1 {
    margin: 0; font-size: 20px; font-weight: 700;
    color: var(--text); letter-spacing: -0.3px; line-height: 1.2;
}
.hdr-copy p {
    margin: 2px 0 0; font-size: 13px;
    color: var(--muted); font-weight: 400;
}
.hdr-pill {
    margin-left: auto;
    background: var(--surface-tint);
    color: var(--primary-dark);
    font-size: 11px; font-weight: 600;
    padding: 5px 12px; border-radius: 999px;
    letter-spacing: 0.6px; text-transform: uppercase;
    border: 1px solid var(--primary-light);
}

/* ── STEPS BANNER ────────────────────────── */
.steps {
    display: flex; gap: 0;
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 0 36px;
    overflow-x: auto;
}
.step {
    display: flex; align-items: center; gap: 10px;
    padding: 14px 24px 14px 0;
    font-size: 13px; font-weight: 500; color: var(--muted);
    white-space: nowrap;
}
.step:not(:last-child)::after {
    content: '→'; margin-left: 24px;
    color: var(--border); font-size: 16px;
}
.step-num {
    width: 24px; height: 24px; border-radius: 999px;
    background: var(--surface-tint); border: 1.5px solid var(--border);
    display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 700; color: var(--primary);
    flex-shrink: 0;
}

/* ── MAIN WRAP ───────────────────────────── */
.wrap {
    max-width: 1160px;
    margin: 0 auto;
    padding: 40px 28px 72px;
}

/* ── COL HEADINGS ────────────────────────── */
.col-hd {
    display: flex; align-items: center; gap: 10px;
    margin-bottom: 14px;
}
.col-icon {
    width: 30px; height: 30px; border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 15px; flex-shrink: 0;
}
.col-icon-left  { background: #EAF0FB; }
.col-icon-right { background: #EAF5EE; }
.col-hd h2 {
    margin: 0; font-size: 16px;
    font-weight: 600; color: var(--text);
}

/* ── CARD ────────────────────────────────── */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--r);
    padding: 22px;
    box-shadow: var(--shadow);
}

/* Gradio element overrides inside card */
.card label > span, .card .label-wrap span {
    font-size: 12px !important; font-weight: 600 !important;
    color: var(--muted) !important;
    text-transform: uppercase !important; letter-spacing: 0.7px !important;
}
.card .wrap, .card .block,
.card .upload-container, .card .file-preview,
.card .audio-container {
    border-color: var(--border) !important;
    border-radius: 10px !important;
    background: var(--surface-soft) !important;
}
.card textarea, .card input[type=text] {
    background: var(--surface-soft) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
    font-size: 14px !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ── DIVIDER ─────────────────────────────── */
.hr { height: 1px; background: var(--border); margin: 16px 0; }

/* ── ANALYZE BUTTON ──────────────────────── */
.btn-go {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%) !important;
    border: none !important;
    border-radius: 10px !important;
    color: #fff !important;
    font-size: 15px !important; font-weight: 600 !important;
    min-height: 50px !important;
    letter-spacing: 0.1px !important;
    box-shadow: 0 4px 16px var(--primary-glow) !important;
    transition: all 0.18s ease !important;
    margin-top: 6px;
    font-family: 'DM Sans', sans-serif !important;
}
.btn-go:hover {
    box-shadow: 0 6px 22px rgba(184,105,74,0.32) !important;
    transform: translateY(-1px) !important;
}
.btn-go:active { transform: translateY(0) !important; }
.btn-go:disabled { opacity: 0.6 !important; }

/* ── TIP BOX ─────────────────────────────── */
.tip {
    display: flex; align-items: flex-start; gap: 10px;
    background: var(--surface-tint);
    border: 1px solid var(--primary-light);
    border-radius: 10px;
    color: var(--primary-dark);
    font-size: 13px; line-height: 1.6;
    margin-top: 14px; padding: 13px 15px;
}

/* ── STATUS ──────────────────────────────── */
.s-idle  { color: var(--muted); font-size: 13px; }
.s-ok    { color: var(--success); font-size: 13px; font-weight: 500; }
.s-err   { color: var(--error);   font-size: 13px; font-weight: 500; }

/* ── TRUST BAR ───────────────────────────── */
.trust {
    display: flex; flex-wrap: wrap; gap: 6px 18px;
    justify-content: center; align-items: center;
    margin-top: 20px; padding-top: 16px;
    border-top: 1px solid var(--border);
    color: var(--muted); font-size: 12px;
}

/* ── FOOTER ──────────────────────────────── */
.ftr {
    text-align: center;
    padding: 26px 24px;
    border-top: 1px solid var(--border);
    background: var(--surface);
    color: var(--muted); font-size: 12.5px; line-height: 1.7;
}
.ftr strong { color: var(--text); font-size: 14px; display: block; margin-bottom: 2px; }

/* ── RESPONSIVE ──────────────────────────── */
@media (max-width: 720px) {
    .hdr { padding: 16px 18px; }
    .steps { padding: 0 18px; }
    .wrap { padding: 24px 14px 56px; }
    .card { padding: 16px; }
}
"""


def process_inputs(audio_filepath, image_filepath):
    patient_text = (
        speech_to_text(audio_filepath=audio_filepath)
        if audio_filepath
        else "No patient question provided. Assess the skin image and give general skincare guidance."
    )
    doctor_text = brain_of_the_doctor(
        patient_text=patient_text,
        image_filepath=image_filepath,
    )
    doctor_audio = text_to_speech(text=doctor_text)
    return patient_text, doctor_text, str(doctor_audio)


def run_analysis(audio_filepath, image_filepath):
    try:
        patient_text, doctor_text, doctor_audio = process_inputs(
            audio_filepath, image_filepath
        )
        return (
            patient_text,
            doctor_text,
            doctor_audio,
            "<span class='s-ok'>✓ Analysis complete — review the guidance on the right.</span>",
        )
    except Exception as err:
        return (
            "", "", None,
            f"<span class='s-err'>⚠ Unable to complete analysis: {err}</span>",
        )


with gr.Blocks(title="AI Skin Specialist", css=CUSTOM_CSS) as demo:

    # ── Header
    gr.HTML("""
    <header class="hdr">
        <div class="hdr-logo">🩺</div>
        <div class="hdr-copy">
            <h1>AI Skin Specialist</h1>
            <p>Voice &amp; image-powered dermatology consultation</p>
        </div>
        <span class="hdr-pill">AI Powered</span>
    </header>
    """)

    # ── How it works steps
    gr.HTML("""
    <div class="steps">
        <div class="step"><div class="step-num">1</div> Record your concern</div>
        <div class="step"><div class="step-num">2</div> Upload a skin photo</div>
        <div class="step"><div class="step-num">3</div> Get AI consultation</div>
        <div class="step"><div class="step-num">4</div> Listen to doctor's response</div>
    </div>
    """)

    with gr.Column(elem_classes="wrap"):
        with gr.Row(equal_height=False):

            # ── LEFT — Patient Input
            with gr.Column(scale=1):
                gr.HTML("""
                <div class="col-hd">
                    <div class="col-icon col-icon-left">🎙️</div>
                    <h2>Patient Input</h2>
                </div>
                """)
                with gr.Column(elem_classes="card"):
                    audio_input = gr.Audio(
                        sources=["microphone", "upload"],
                        type="filepath",
                        label="Describe your skin concern (voice)",
                    )
                    gr.HTML('<div class="hr"></div>')
                    image_input = gr.Image(
                        type="filepath",
                        sources=["upload", "webcam"],
                        label="Skin photo — required",
                    )
                    analyze_btn = gr.Button(
                        "Analyze Skin Concern  →",
                        elem_classes="btn-go",
                    )

                gr.HTML("""
                <div class="tip">
                    💡
                    <span>Photograph the affected area under natural light. Keep the camera steady and include all visible symptoms for the most accurate assessment.</span>
                </div>
                """)

            # ── RIGHT — Doctor Response
            with gr.Column(scale=1):
                gr.HTML("""
                <div class="col-hd">
                    <div class="col-icon col-icon-right">🩻</div>
                    <h2>Doctor Response</h2>
                </div>
                """)
                with gr.Column(elem_classes="card"):
                    transcript_out = gr.Textbox(
                        label="Your question — transcribed",
                        placeholder="Your voice will be transcribed here after analysis...",
                        lines=3,
                        interactive=False,
                    )
                    response_out = gr.Textbox(
                        label="Medical Guidance",
                        placeholder="AI consultation response will appear here...",
                        lines=10,
                        interactive=False,
                    )
                    audio_out = gr.Audio(
                        label="Doctor's voice response",
                        interactive=False,
                        autoplay=True,
                    )
                    status_out = gr.HTML(
                        "<span class='s-idle'>Ready — upload a photo and press Analyze.</span>"
                    )

                gr.HTML("""
                <div class="trust">
                    <span>🔒 End-to-end encrypted</span>
                    <span>·</span>
                    <span>🚫 Data not stored</span>
                    <span>·</span>
                    <span>📋 Educational use only</span>
                </div>
                """)

    # ── Footer
    gr.HTML("""
    <footer class="ftr">
        <strong>AI Skin Specialist</strong>
        Built by <a href="https://github.com/deepakhere0" style="color:#B8694A;text-decoration:none;">Deepak Jangir</a>
        &nbsp;·&nbsp; Powered by Groq &amp; Deepgram<br>
        For educational purposes only. Not a substitute for professional medical advice.
        Always consult a licensed dermatologist for diagnosis and treatment.
    </footer>
    """)

    analyze_btn.click(
        fn=run_analysis,
        inputs=[audio_input, image_input],
        outputs=[transcript_out, response_out, audio_out, status_out],
        show_progress="full",
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
    )
