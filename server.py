from flask import Flask, request, send_file, jsonify
from gtts import gTTS
import io

app = Flask(__name__)

@app.route("/", methods=["GET"])
def health():
    return jsonify({"ok": True})

@app.route("/tts", methods=["POST"])
def tts():
    try:
        data = request.get_json(force=True) or {}
        text = (data.get("text") or "").strip()
        lang = (data.get("lang") or "en").strip()
        slow = bool(data.get("slow", False))
        if not text:
            return jsonify({"error": "No text provided"}), 400
        tts = gTTS(text, lang=lang, slow=slow)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return send_file(buf, mimetype="audio/mpeg", as_attachment=True, download_name="voice.mp3")
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
