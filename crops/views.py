
from django.shortcuts import render
import joblib
from pathlib import Path
# Model File Path
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "crops" / "ml_model" / "crop_model.pkl"


# Home Page
def home(request):
    return render(request, 'home.html')


# About Page
def about(request):
    return render(request, 'about.html')


# Prediction Page
def prediction(request):
    result = None
    error = None
    crop_info = None
    crop_image = None

    # Crop Information
    crop_details = {
        "rice": {
            "description": "Rice is an important food crop grown in warm and humid conditions.",
            "tips": "Maintain sufficient water, use fertile soil and control weeds regularly."
        },
        "maize": {
            "description": "Maize is a cereal crop used for food and animal feed.",
            "tips": "Provide good sunlight, proper irrigation and well-drained soil."
        },
        "banana": {
            "description": "Banana is a tropical fruit crop grown in warm climates.",
            "tips": "Maintain soil moisture and provide organic manure."
        },
        "mango": {
            "description": "Mango is a tropical fruit known for its sweet taste.",
            "tips": "Provide sunlight, well-drained soil and regular pruning."
        },
        "muskmelon": {
            "description": "Muskmelon is a sweet fruit crop that grows well in warm weather.",
            "tips": "Use well-drained soil, provide sunlight and avoid waterlogging."
        },
        "watermelon": {
            "description": "Watermelon is a summer fruit crop with high water content.",
            "tips": "Provide warm temperatures, sufficient sunlight and regular watering."
        },
        "cotton": {
            "description": "Cotton is an important commercial crop used in the textile industry.",
            "tips": "Use well-drained soil and monitor the crop for pests."
        },
        "coffee": {
            "description": "Coffee is a plantation crop grown for its valuable beans.",
            "tips": "Provide suitable shade, moisture and well-drained soil."
        }
    }

    # Crop Images
    crop_images = {
        "rice": "images/crops/rice.jpg",
        "maize": "images/crops/maize.jpg",
        "banana": "images/crops/banana.jpg",
        "mango": "images/crops/mango.jpg",
        "muskmelon": "images/crops/muskmelon.jpg",
        "watermelon": "images/crops/watermelon.jpg",
        "cotton": "images/crops/cotton.jpg",
        "coffee": "images/crops/coffee.jpg"
    }

    # Check Form Submission
    if request.method == 'POST':
        try:
            # Load Machine Learning Model
            model = joblib.load(MODEL_PATH)

            # Get User Inputs
            nitrogen = float(request.POST.get('nitrogen'))
            phosphorus = float(request.POST.get('phosphorus'))
            potassium = float(request.POST.get('potassium'))
            temperature = float(request.POST.get('temperature'))
            humidity = float(request.POST.get('humidity'))
            ph = float(request.POST.get('ph'))
            rainfall = float(request.POST.get('rainfall'))

            # Prepare Input Data
            input_data = [[
                nitrogen,
                phosphorus,
                potassium,
                temperature,
                humidity,
                ph,
                rainfall
            ]]

            # Predict Crop
            result = model.predict(input_data)[0]

            # Get Crop Image
            crop_image = crop_images.get(result.lower())

            # Get Crop Information
            crop_info = crop_details.get(
                result.lower(),
                {
                    "description": result.title() + " is recommended based on your soil and weather conditions.",
                    "tips": "Maintain suitable soil moisture and provide proper crop care."
                }
            )

        except Exception as e:
            error = "Prediction failed. Please check your input values."
            print("Prediction Error:", e)

    # Display Prediction Result
    return render(request, 'prediction.html', {
        'result': result,
        'error': error,
        'crop_info': crop_info,
        'crop_image': crop_image
    })
