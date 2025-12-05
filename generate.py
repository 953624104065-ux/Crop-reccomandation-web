from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("reccomand.csv")  # Columns: Pincode, SoilType, MainCrop, RecommendedIntercrop




@app.route('/')
def home():
    return render_template('index.html')

@app.route('/read')
def explore():
    return render_template('read.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/get_result', methods=['POST'])
def get_result():
    pincode = request.form.get('pincode')
    
    if not (pincode and pincode.isdigit() and len(pincode) == 6 and pincode.startswith('6')):
        return jsonify({
            "soil": "⚠️ Please enter a valid Tamil Nadu Pincode!",
            "crop": "N/A",
            "intercrop": "N/A",
            "rainfall": "N/A",
            "temperature": "N/A"
        })

    pincode = int(pincode)
    data = df[df['Pincode'] == pincode]

    if not data.empty:
        soil = data.iloc[0]['SoilType']
        crop = data.iloc[0]['MainCrop']
        intercrop = data.iloc[0]['RecommendedIntercrop']
        climate_info = {
    "Black": {"Rainfall": "500–1000 mm", "Temperature": "25–35 °C"},
    "Red": {"Rainfall": "600–800 mm", "Temperature": "27–33 °C"},
    "Alluvial": {"Rainfall": "1000–2000 mm", "Temperature": "20–30 °C"},
    "Laterite": {"Rainfall": "2000–3000 mm", "Temperature": "24–31 °C"},
    "Sandy": {"Rainfall": "400–700 mm", "Temperature": "30–38 °C"},
    "Clayey": {"Rainfall": "800–1200 mm", "Temperature": "25–32 °C"},
}
        # Get ideal rainfall and temperature
        rainfall = climate_info.get(soil, {}).get("Rainfall", "Unknown")
        temperature = climate_info.get(soil, {}).get("Temperature", "Unknown")
    else:
        soil = "🌾 Your city or town is not suitable for planting."
        crop = "N/A"
        intercrop = "N/A"
        rainfall = "N/A"
        temperature = "N/A"

    return jsonify({
        "soil": soil,
        "crop": crop,
        "intercrop": intercrop,
        "rainfall": rainfall,
        "temperature": temperature
    })

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)
