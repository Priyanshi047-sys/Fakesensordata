from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

# 🔐 Authorized devices
AUTHORIZED_DEVICES = {
    "sensor_1": "key123",
    "sensor_2": "key456"
}

@app.route('/')
def index():
    return render_template('index.html')


# 📥 Receive sensor data
@app.route('/data', methods=['POST'])
def receive_data():
    data = request.json

    device_id = data.get("device_id")
    api_key = data.get("api_key")

    # 🔐 Authentication
    if device_id not in AUTHORIZED_DEVICES or AUTHORIZED_DEVICES[device_id] != api_key:
        return jsonify({"error": "Unauthorized device"}), 403

    # 🔗 Send data to Node.js blockchain API
    try:
        response = requests.post("http://127.0.0.1:3000/store", json=data)
        return jsonify({
            "message": "Stored in blockchain",
            "node_response": response.json()
        })
    except:
        return jsonify({"error": "Blockchain API not running"}), 500


# 📤 Get data from blockchain API
@app.route('/get-data', methods=['GET'])
def get_data():
    try:
        response = requests.get("http://127.0.0.1:3000/data")
        return jsonify(response.json())
    except:
        return jsonify({"error": "Blockchain API not running"}), 500
import subprocess

@app.route('/query/<asset_id>')
def query_asset(asset_id):
    try:
        command = f"""
cd ~/fabric-samples/test-network;
export PATH=${{PWD}}/../bin:$PATH;
export FABRIC_CFG_PATH=${{PWD}}/../config/;
export CORE_PEER_TLS_ENABLED=true;
export CORE_PEER_LOCALMSPID="Org1MSP";
export CORE_PEER_TLS_ROOTCERT_FILE=${{PWD}}/organizations/peerOrganizations/org1.example.com/peers/peer0.org1.example.com/tls/ca.crt;
export CORE_PEER_MSPCONFIGPATH=${{PWD}}/organizations/peerOrganizations/org1.example.com/users/Admin@org1.example.com/msp;
export CORE_PEER_ADDRESS=localhost:7051;
peer chaincode query -C mychannel -n basic -c '{{"Args":["ReadAsset","{asset_id}"]}}'
"""

        result = subprocess.check_output(command, shell=True, executable="/bin/bash")
        return result.decode()

    except Exception as e:
        return {"error": str(e)}

if __name__ == '__main__':
    app.run(debug=True)