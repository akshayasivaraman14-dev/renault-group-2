from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load("network_traffic_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    advice = None
    voice_text = None

    if request.method == "POST":
        data = pd.DataFrame([{
            "Duration": float(request.form["duration"]),
            "Protocol": int(request.form["protocol"]),
            "Packet_Size": float(request.form["packet_size"]),
            "Flow_Bytes": float(request.form["flow_bytes"]),
            "Flow_Packets": float(request.form["flow_packets"])
        }])

        prediction = model.predict(data)[0]

        if prediction == 0:
            result = "🟢 NORMAL NETWORK TRAFFIC"
            advice = "Network is stable. No threat detected."
            voice_text = "Bro, network traffic is normal. No action is required."
        else:
            result = "🔴 ABNORMAL NETWORK TRAFFIC DETECTED"
            advice = (
                "Possible intrusion detected.\n"
                "Inspect firewall logs.\n"
                "Monitor suspicious traffic.\n"
                "Isolate affected systems."
            )
            voice_text = (
                "Bro, alert. Abnormal network traffic detected. "
                "Immediate action is required."
            )

    return render_template(
        "index.html",
        result=result,
        advice=advice,
        voice_text=voice_text
    )

if __name__ == "__main__":
    app.run(debug=True)
