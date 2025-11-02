from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Load laws data
with open("laws.json", "r", encoding="utf-8") as f:
    laws_data = json.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_law", methods=["POST"])
def get_law():
    data = request.get_json()
    user_input = data.get("law_input", "").lower()
    district = data.get("district", "திருநெல்வேலி")

    # Search for matching keywords
    for category, details in laws_data.items():
        for keyword in details["keywords"]:
            if keyword in user_input:
                info = details["info"]
                response = f"📘 சட்டம்: {info['law']}\n📖 பிரிவு: {info['section']}\n📅 ஆண்டு: {info['year']}\n📝 விளக்கம்: {info['description']}\n📍 மாவட்டம்: {district}\n🏛️ மாவட்ட சட்ட சேவை ஆணையம், {district}\n☎️ தொலைபேசி: 0462-2575066\n📞 இலவச அழைப்பு: 1800-4252-441"
                return jsonify({"reply": response})
    
    return jsonify({"reply": "மன்னிக்கவும், அதற்கான தகவல் தற்போது இல்லை."})

if __name__ == "__main__":
    from waitress import serve
    serve(app, host="0.0.0.0", port=8080)