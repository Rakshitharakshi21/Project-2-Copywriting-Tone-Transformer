🚀 Project 2: Automated Copywriting & Tone Transformer
Batch: 2026 | Powered by DecodeLabs

🎯 Goal
To build a Python-based inference engine that takes raw product variables and dynamically generates platform-specific marketing copy by precisely adjusting LLM hyperparameters (Temperature and Top_P).

🛠️ Tech Stack
Language: Python
LLM Provider: Groq (llama-3.1-8b-instant) — Chosen for high-speed, low-latency inference.
Environment Management: python-dotenv — For secure API key handling.
🏗️ Architecture & Approach
Instead of a monolithic script, the pipeline was separated into three distinct modules to demonstrate scalable orchestration:

📝 prompt_builder.py (Dynamic Orchestration)Compiles a "Master Instruction Template". It injects user variables (Product_Name, Tone) and applies conditional logic (if/elif) to inject platform-specific constraints (e.g., character limits for Instagram, subject-line formatting for Email, strict no-emoji rules for LinkedIn).
🧠 ai_client.py (Inference Logic)Handles the pure API connection. Exposes temperature and top_p as explicit parameters to control the model's creative variance programmatically.
🎛️ main.py (Control Center)Handles user interaction via CLI and routes data seamlessly between the builder and the client.
🌟 Key Skills Demonstrated
Dynamic Prompt Compilation: Moving beyond basic chat to programmatic string template injection.
Inference Parameter Tuning:
Temperature: Tested how low values (0.2) yield safe, predictable brand consistency, while high values (1.5) introduce creative, abstract phrasing.
Top_P: Integrated into the API call to control vocabulary diversity.
Comparison Mode (Edge Feature): Built an interactive mode to run the exact same prompt at opposite ends of the Temperature spectrum to visually demonstrate parameter control.