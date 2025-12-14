"""
Flask Backend API for Smart Streetlight Energy Analysis Platform
=================================================================

This module provides RESTful API endpoints for:
1. Uploading CSV datasets
2. Running unsupervised ML analysis
3. Returning structured JSON results

The API is designed to be stateless and works with any dataset
following the required schema.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import io
import traceback
from ml_engine import StreetlightMLEngine

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Initialize ML Engine
ml_engine = StreetlightMLEngine()


@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify API is running.
    """
    return jsonify({
        'status': 'healthy',
        'service': 'Smart Streetlight Energy Analysis API',
        'version': '1.0.0'
    })


@app.route('/api/analyze', methods=['POST'])
def analyze_data():
    """
    Main endpoint to analyze uploaded CSV data.
    
    Expects:
        - CSV file in multipart form data with key 'file'
        
    Returns:
        - JSON response with complete analysis results including:
            - Dataset information
            - Elbow analysis data
            - PCA visualization data
            - Cluster statistics and interpretations
            - Actionable insights
    """
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No file uploaded. Please upload a CSV file.'
            }), 400
        
        file = request.files['file']
        
        # Check if filename is empty
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected. Please choose a CSV file.'
            }), 400
        
        # Check file extension
        if not file.filename.lower().endswith('.csv'):
            return jsonify({
                'success': False,
                'error': 'Invalid file format. Please upload a CSV file.'
            }), 400
        
        # Read CSV file
        try:
            csv_content = file.read().decode('utf-8')
            df = pd.read_csv(io.StringIO(csv_content))
        except Exception as e:
            return jsonify({
                'success': False,
                'error': f'Error reading CSV file: {str(e)}'
            }), 400
        
        # Validate required columns
        required_columns = ['Streetlight_ID', 'Avg_Energy_kWh', 'Daily_Usage_Hours', 
                          'Light_Intensity', 'Fault_Count']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            return jsonify({
                'success': False,
                'error': f'Missing required columns: {missing_columns}. '
                        f'Required columns are: {required_columns}'
            }), 400
        
        # Check if dataset is too small
        if len(df) < 10:
            return jsonify({
                'success': False,
                'error': 'Dataset too small. Please provide at least 10 records.'
            }), 400
        
        # Run ML analysis
        engine = StreetlightMLEngine()
        results = engine.analyze(df)
        
        # Add dataset preview (first 5 rows)
        results['data_preview'] = df.head(10).to_dict(orient='records')
        
        return jsonify(results)
    
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': f'Data validation error: {str(e)}'
        }), 400
    
    except Exception as e:
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Analysis failed: {str(e)}'
        }), 500


@app.route('/api/sample-datasets', methods=['GET'])
def list_sample_datasets():
    """
    List available sample datasets for testing.
    """
    datasets = [
        {
            'name': 'Normal City',
            'filename': 'normal_city.csv',
            'description': 'Balanced energy consumption with stable usage patterns'
        },
        {
            'name': 'Energy Wastage City',
            'filename': 'energy_wastage_city.csv',
            'description': 'Contains high-energy consuming streetlights'
        },
        {
            'name': 'Faulty City',
            'filename': 'faulty_city.csv',
            'description': 'High fault counts and maintenance-required lights'
        },
        {
            'name': 'Mixed Smart City',
            'filename': 'mixed_city.csv',
            'description': 'Complex, overlapping patterns for robustness testing'
        }
    ]
    
    return jsonify({
        'success': True,
        'datasets': datasets
    })


@app.route('/api/schema', methods=['GET'])
def get_schema():
    """
    Return the expected CSV schema for documentation.
    """
    schema = {
        'columns': [
            {
                'name': 'Streetlight_ID',
                'type': 'string',
                'description': 'Unique identifier for each streetlight (e.g., SL-00001)',
                'required': True
            },
            {
                'name': 'Avg_Energy_kWh',
                'type': 'float',
                'description': 'Average energy consumption in kilowatt-hours',
                'required': True,
                'typical_range': '1-25'
            },
            {
                'name': 'Daily_Usage_Hours',
                'type': 'float',
                'description': 'Average daily operating hours',
                'required': True,
                'typical_range': '4-16'
            },
            {
                'name': 'Light_Intensity',
                'type': 'float',
                'description': 'Brightness level on 0-100 scale',
                'required': True,
                'typical_range': '10-100'
            },
            {
                'name': 'Fault_Count',
                'type': 'integer',
                'description': 'Number of reported faults/malfunctions',
                'required': True,
                'typical_range': '0-10'
            }
        ],
        'example_row': {
            'Streetlight_ID': 'SL-00001',
            'Avg_Energy_kWh': 8.5,
            'Daily_Usage_Hours': 10.2,
            'Light_Intensity': 65,
            'Fault_Count': 1
        }
    }
    
    return jsonify({
        'success': True,
        'schema': schema
    })


if __name__ == '__main__':
    print("=" * 60)
    print("Smart Streetlight Energy Analysis API")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("API will be available at: http://localhost:5000")
    print("\nEndpoints:")
    print("  GET  /api/health          - Health check")
    print("  POST /api/analyze         - Analyze CSV data")
    print("  GET  /api/sample-datasets - List sample datasets")
    print("  GET  /api/schema          - Get expected CSV schema")
    print("\n" + "=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
