from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CSS = (BASE_DIR / "styles.css").read_text(
    encoding="utf-8"
)

JS = None

HEADER = """
<div class="hero">

    <div class="hero-badge">
        <span class="status-dot"></span>
        AI DIGITAL TWIN
    </div>

    <h1>Youssef Rifat</h1>

    <h2>Generative AI Engineer</h2>

    <p>
        Meet my AI-powered digital twin.
        Explore my professional background, technical skills,
        AI projects, and collaboration opportunities through
        an intelligent conversational experience.
    </p>

    <div class="tech-stack">
        <span class="tech-badge">Generative AI</span>
        <span class="tech-badge">LLMs</span>
        <span class="tech-badge">AI Agents</span>
        <span class="tech-badge">Python</span>
        <span class="tech-badge">Tool Calling</span>
    </div>

</div>
"""

FOOTER = """
<div class="custom-footer">

    <strong>Designed & Developed by Youssef Rifat</strong>

    <br>

    Powered by Python, Ollama, Gradio & Agentic AI

    <br>

    AI-generated responses may contain inaccuracies.
    Contact details and unanswered questions may be sent
    to the developer through a notification service.

</div>
"""

EXAMPLES = [
    "Tell me about your professional background.",
    "What are your technical skills?",
    "What AI projects have you developed?",
    "What is your experience with AI Agents?",
    "What technologies do you work with?",
    "How can I collaborate with you?"
]