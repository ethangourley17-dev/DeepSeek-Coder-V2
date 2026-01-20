# Roofing AI Sales Tool - Codespace Setup

This document explains how to run the j2_app.py Streamlit application in GitHub Codespaces.

## Files Added for Codespace Support

- **`.devcontainer/devcontainer.json`**: Configuration for GitHub Codespaces development environment
- **`requirements.txt`**: Python dependencies required for the application
- **`satellite_api.py`**: Module for fetching satellite imagery (stub implementation)
- **`solar_api.py`**: Module for fetching solar potential data (stub implementation)
- **`measurement_engine.py`**: Cost estimation and analysis engine
- **`report_builder.py`**: Professional report generation module
- **`job_manager.py`**: Job management module
- **`figures/`**: Directory containing logos, badges, and visual assets

## Quick Start in Codespaces

### 1. Open in Codespaces

When you open this repository in GitHub Codespaces, the environment will automatically:
- Set up Python 3.11
- Install all dependencies from `requirements.txt`
- Configure VS Code with Python extensions
- Forward port 8501 for the Streamlit app

### 2. Run the Application

```bash
streamlit run j2_app.py
```

The application will be available at `http://localhost:8501` (automatically forwarded by Codespaces).

### 3. Using the Application

The Roofing AI Sales Tool provides:
- **Property Configuration**: Input address, coordinates, roof measurements
- **Satellite Imagery**: View property satellite images (requires Google Maps API key)
- **AI Condition Assessment**: Analyze roof damage probability
- **Cost Estimation**: Detailed breakdown of removal, materials, and labor costs
- **Material Comparison**: Compare different roofing material options
- **ROI Analysis**: Calculate property value increase and solar savings
- **Professional Reports**: Generate downloadable HTML reports

## Configuration

### Google Maps API Key

To enable satellite imagery and solar data features:
1. Get a Google Maps API key from [Google Cloud Console](https://console.cloud.google.com/)
2. Enable the following APIs:
   - Google Maps Static API
   - Google Solar API (if available)
3. Enter your API key in the sidebar when running the app

### Default Values

The application includes default values for quick testing:
- Address: 51046 Range Road 224
- Latitude: 53.4357
- Longitude: -113.2185
- Roof Area: 3400 sq ft
- Roof Pitch: 20 degrees
- Solar Capacity: 10.5 kW

## Module Implementation Status

### ✅ Implemented (Stub/Basic)
- `satellite_api.py`: Returns None for images (needs API integration)
- `solar_api.py`: Returns default solar data (needs API integration)
- `measurement_engine.py`: Full basic implementation with cost calculations
- `report_builder.py`: Basic HTML report generation
- `job_manager.py`: Simple job tracking system

### 🔧 To Be Completed
- Actual Google Maps Static API integration in `satellite_api.py`
- Actual Google Solar API integration in `solar_api.py`
- Enhanced report templates with charts and images
- Database integration for job persistence
- Authentication and user management

## Development

### File Structure
```
DeepSeek-Coder-V2/
├── .devcontainer/
│   └── devcontainer.json       # Codespace configuration
├── figures/                     # Visual assets
│   ├── badge.svg
│   ├── logo.svg
│   ├── long_context.png
│   ├── model_price.jpg
│   ├── performance.png
│   └── qr.jpeg
├── j2_app.py                   # Main Streamlit application
├── satellite_api.py            # Satellite imagery module
├── solar_api.py                # Solar data module
├── measurement_engine.py       # Cost estimation engine
├── report_builder.py           # Report generation
├── job_manager.py              # Job management
└── requirements.txt            # Python dependencies
```

### Adding Features

1. **Custom Cost Formulas**: Edit `measurement_engine.py` → `CostEstimator` class
2. **New Material Types**: Edit `measurement_engine.py` → `MaterialComparator` class
3. **Report Templates**: Edit `report_builder.py` → `generate_html()` method
4. **API Integration**: Implement actual API calls in `satellite_api.py` and `solar_api.py`

## Troubleshooting

### Port Already in Use
If port 8501 is already in use:
```bash
streamlit run j2_app.py --server.port 8502
```

### Missing Dependencies
Reinstall dependencies:
```bash
pip install -r requirements.txt
```

### API Key Issues
- Ensure your Google Maps API key is valid
- Check that required APIs are enabled in Google Cloud Console
- Verify billing is enabled for your Google Cloud project

## Support

For issues specific to the DeepSeek-Coder-V2 model, refer to the main [README.md](README.md).

For Streamlit application issues, check the [Streamlit documentation](https://docs.streamlit.io/).
