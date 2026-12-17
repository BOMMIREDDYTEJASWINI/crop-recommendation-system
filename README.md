# Crop Recommendation System 🌱

## 1. Project Overview

Crop Recommendation System is a Machine Learning based web application developed using Python and Django.

This project recommends the most suitable crop based on soil nutrients and weather conditions. It helps farmers make better farming decisions.

## 2. Objectives

- To recommend suitable crops based on soil conditions.
- To analyze soil nutrients and weather parameters.
- To help farmers improve crop selection.
- To provide crop information and growing tips.

## 3. Technologies Used

- **Frontend:** HTML, CSS
- **Backend:** Python, Django
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Model Storage:** Joblib
- **Database:** Not required for the current prediction functionality.

## 4. Machine Learning Algorithm

**Random Forest Classifier**

The Random Forest algorithm is used to predict the suitable crop based on the given input parameters.

## 5. Input Parameters

The application takes the following seven inputs:

1. Nitrogen (N)
2. Phosphorus (P)
3. Potassium (K)
4. Temperature
5. Humidity
6. Soil pH
7. Rainfall

## 6. Project Features

- Home Page
- About Page
- Crop Prediction
- Soil and Weather Analysis
- Crop Images
- Crop Description
- Growing Tips
- Print Prediction Results
- User-friendly Interface

## 7. Supported Crop Images

The application displays images and information for:

1. Rice
2. Maize
3. Banana
4. Mango
5. Muskmelon
6. Watermelon
7. Cotton
8. Coffee

## 8. Project Folder Structure

```text
Crop Recommendation System/
│
├── crops/
│   ├── ml_model/
│   │   ├── train_model.py
│   │   └── crop_model.pkl
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── images/
│   │       └── crops/
│   │
│   ├── templates/
│   │   ├── home.html
│   │   ├── about.html
│   │   └── prediction.html
│   │
│   ├── views.py
│   └── urls.py
│
├── crop_project/
├── dataset/
│   └── Crop_recommendation.csv
│
├── manage.py
└── README.md
```

## 9. How to Run the Project

1. Open the project folder in VS Code.
2. Open the terminal.
3. Activate the virtual environment:

```bash
venv\Scripts\activate
```

4. Install the required packages if needed:

```bash
pip install django pandas numpy scikit-learn joblib
```

5. Run the Django server:

```bash
python manage.py runserver
```

6. Open the browser and visit:

```text
http://127.0.0.1:8000/
```

## 10. Expected Output

The user enters soil and weather details. The Machine Learning model predicts a suitable crop and displays its name, image, description and growing tips.

## 11. Future Enhancements

- Weather API Integration
- Farmer Login and Registration
- More Crop Recommendations
- Multilingual Support
- Improved Crop Information

## 12. Conclusion

The Crop Recommendation System uses Machine Learning to recommend suitable crops based on soil and weather conditions. It provides a simple and user-friendly platform to support better crop selection.

**Project Name:** Crop Recommendation System

**Website Branding:** SmartAgro 🌱