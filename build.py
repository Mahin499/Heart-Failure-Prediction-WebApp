import os
import shutil

SOURCE_DIR = 'stitch_heartpredict_ai_dashboard'
COMPONENTS_DIR = 'components'

JS_SNIPPET = """
<script src="https://cdn.jsdelivr.net/npm/streamlit-component-lib@1.3.0/dist/streamlit.js"></script>
<script>
    function sendAction(action, data={}) {
        window.parent.postMessage({
            isStreamlitMessage: true,
            type: "setComponentValue",
            value: { action: action, data: data }
        }, "*");
    }

    function setFrameHeight() {
        window.parent.postMessage({
            isStreamlitMessage: true,
            type: "setFrameHeight",
            height: document.documentElement.scrollHeight
        }, "*");
    }

    window.addEventListener("load", function() {
        setTimeout(setFrameHeight, 200);
        
        // Auto-bind buttons
        document.querySelectorAll('button, a').forEach(el => {
            const text = el.innerText.trim().toLowerCase();
            if (text.includes("predict now") || text.includes("run prediction analysis") || text.includes("recalculate risk") || text.includes("prediction")) {
                el.addEventListener("click", (e) => {
                    e.preventDefault();
                    if (el.type === "button" && el.closest("form")) {
                        // Gather form data
                        const form = el.closest("form");
                        const data = {};
                        let valid = true;
                        form.querySelectorAll('input, select').forEach(input => {
                            if (!input.value) valid = false;
                            data[input.id] = input.value;
                        });
                        if (!valid) {
                            alert("Please fill all fields");
                            return;
                        }
                        sendAction("predict", data);
                    } else {
                        sendAction("navigate", { page: "predict" });
                    }
                });
            } else if (text.includes("learn more") || text.includes("about") || text.includes("contact support") || text.includes("terms of service") || text.includes("privacy policy")) {
                el.addEventListener("click", (e) => { e.preventDefault(); sendAction("navigate", { page: "about" }); });
            } else if (text.includes("back to home") || text.includes("home") || text.includes("dashboard")) {
                el.addEventListener("click", (e) => { e.preventDefault(); sendAction("navigate", { page: "home" }); });
            } else if (text.includes("view analytics") || text.includes("clinical validation") || text.includes("history")) {
                el.addEventListener("click", (e) => { e.preventDefault(); sendAction("navigate", { page: "analytics" }); });
            } else if (text.includes("github")) {
                el.addEventListener("click", (e) => { e.preventDefault(); window.open("https://github.com", "_blank"); });
            }
        });
    });

    window.addEventListener("resize", setFrameHeight);
</script>
"""

MAPPING = [
    ('heartpredict_ai_home', 'home'),
    ('heartpredict_ai_about', 'about'),
    ('heartpredict_ai_predict', 'predict'),
    ('heartpredict_ai_results_high_risk', 'results'),
    ('heartpredict_ai_results_high_risk', 'analytics') # duplicate it for analytics
]

def build():
    if not os.path.exists(COMPONENTS_DIR):
        os.makedirs(COMPONENTS_DIR)
        
    for stitch_folder, comp_name in MAPPING:
        src_path = os.path.join(SOURCE_DIR, stitch_folder, 'code.html')
        dest_folder = os.path.join(COMPONENTS_DIR, comp_name)
        os.makedirs(dest_folder, exist_ok=True)
        
        dest_path = os.path.join(dest_folder, 'index.html')
        
        with open(src_path, 'r', encoding='utf-8') as f:
            html = f.read()
            
        # Inject JS before closing body tag
        html = html.replace('</body>', JS_SNIPPET + '\n</body>')
        
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(html)
            
        print(f"Built component: {comp_name}")

if __name__ == "__main__":
    build()
