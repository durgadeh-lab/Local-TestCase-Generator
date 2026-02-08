from flask import Flask, request, jsonify
from flask_cors import CORS
from generator import TestCaseGenerator
import traceback

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize the Generator (Nexus Layer)
# Using 'llama3.2' as agreed in Phase 2
generator = TestCaseGenerator(model_name="llama3.2")

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "model": generator.model_name})

@app.route('/generate', methods=['POST'])
def generate_tests():
    try:
        data = request.get_json()
        if not data or 'description' not in data:
            return jsonify({"error": "Missing 'description' in request body"}), 400
        
        user_input = data['description']
        print(f"Received request for: {user_input[:50]}...")
        
        # Call the Logic Layer
        test_cases = generator.generate_test_cases(user_input)
        
        return jsonify({"test_cases": test_cases})
    
    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Flask Backend on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
