# Smart Farming - Crop Recommendation System

A machine learning-powered web application that recommends the most suitable crop to grow based on soil and environmental parameters.

## 🌾 Overview

This project uses machine learning algorithms to analyze soil nutrients (N, P, K), environmental factors (temperature, humidity, rainfall), and pH levels to recommend the optimal crop for cultivation. The system helps farmers make data-driven decisions to maximize crop yield and sustainability.

## ✨ Features

- **Intelligent Crop Prediction**: Recommends crops from 22 different varieties including rice, wheat, maize, cotton, coffee, and more
- **Multi-Model Approach**: Implements and compares three ML algorithms:
  - Random Forest Classifier
  - Support Vector Machine (SVM)
  - XGBoost Classifier
- **User-Friendly Web Interface**: Django-based web application for easy interaction
- **Real-time Predictions**: Instant crop recommendations based on input parameters
- **Data-Driven Insights**: Built on a dataset of 2,200 agricultural samples

## 📊 Dataset Features

The model analyzes the following parameters:

| Parameter | Description |
|-----------|-------------|
| **N** | Nitrogen content in soil (kg/ha) |
| **P** | Phosphorus content in soil (kg/ha) |
| **K** | Potassium content in soil (kg/ha) |
| **Temperature** | Ambient temperature (°C) |
| **Humidity** | Relative humidity (%) |
| **pH** | Soil pH level |
| **Rainfall** | Annual rainfall (mm) |

## 🎯 Supported Crops

The system can recommend 22 different crops:
- Rice, Maize, Chickpea, Kidney Beans, Pigeon Peas
- Moth Beans, Mung Bean, Blackgram, Lentil
- Pomegranate, Banana, Mango, Grapes, Watermelon
- Muskmelon, Apple, Orange, Papaya, Coconut
- Cotton, Jute, Coffee

## 🛠️ Technology Stack

### Backend & ML
- **Python 3.x**
- **Django** - Web framework
- **scikit-learn** - Machine learning algorithms
- **XGBoost** - Gradient boosting
- **pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Matplotlib & Seaborn** - Data visualization

### Frontend
- HTML5, CSS3, JavaScript
- Django Templates

## 📁 Project Structure

```
SMART FRAMING/
├── BACKEND/
│   └── Smart_farming.ipynb          # ML model training notebook
├── FRONTEND/
│   ├── manage.py                    # Django management script
│   ├── webapp/                      # Main Django app
│   │   ├── models.py               # Database models
│   │   ├── views.py                # View controllers
│   │   └── urls.py                 # URL routing
│   ├── templates/                   # HTML templates
│   ├── static/                      # CSS, JS, images
│   ├── assests/                     # Additional assets
│   ├── *.pkl                        # Trained ML models
│   │   ├── random_forest_model.pkl
│   │   ├── SVM_model.pkl
│   │   ├── XGBoost.pkl
│   │   ├── scaler.pkl
│   │   └── label_encoder.pkl
│   └── db.sqlite3                   # SQLite database
├── DATASET/
│   └── Crop_recommendation.csv      # Training dataset
├── README.md
└── requirements.txt
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd "SMART FRAMING"
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Navigate to Frontend Directory
```bash
cd FRONTEND
```

### Step 5: Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Start Development Server
```bash
python manage.py runserver
```

### Step 7: Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

## 💡 Usage

1. **Input Parameters**: Enter the soil and environmental parameters in the web form:
   - Nitrogen (N), Phosphorus (P), Potassium (K) levels
   - Temperature, Humidity, pH, and Rainfall values

2. **Get Recommendation**: Click the predict button to receive crop recommendations

3. **View Results**: The system will display the most suitable crop based on the input parameters

## 🧪 Model Training

The machine learning models are trained using the Jupyter notebook in the `BACKEND` folder:

1. Open `Smart_farming.ipynb` in Jupyter Notebook or Google Colab
2. Run all cells to train the models
3. The trained models will be saved as `.pkl` files
4. Copy the generated `.pkl` files to the `FRONTEND` directory

### Model Performance
The models are evaluated using:
- Accuracy Score
- Confusion Matrix
- ROC Curve Analysis
- Cross-validation

## 📈 Model Details

- **Random Forest**: Ensemble learning method using multiple decision trees
- **SVM**: Support Vector Machine for multi-class classification
- **XGBoost**: Gradient boosting algorithm for improved accuracy

All models use:
- **StandardScaler** for feature normalization
- **LabelEncoder** for target variable encoding
- **Train-Test Split**: 80-20 ratio

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available for educational and research purposes.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Dataset sourced from agricultural research databases
- Inspired by precision agriculture and sustainable farming practices
- Built to help farmers make informed decisions

## 📧 Contact

For questions or feedback, please reach out through the repository issues section.

---

**Note**: This is a portfolio/educational project demonstrating machine learning applications in agriculture. For production use, please consult with agricultural experts and validate recommendations with local farming conditions.
