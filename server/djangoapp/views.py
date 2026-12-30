import requests
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
from .populate import initiate
from .models import CarMake, CarModel


logger = logging.getLogger(__name__)


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)


def logout_request(request):
    logout(request)
    data = {"userName": ""}
    return JsonResponse(data)


@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    first_name = data['firstName']
    last_name = data['lastName']
    email = data['email']
    username_exist = False
    try:
        User.objects.get(username=username)
        username_exist = True
    except Exception:
        logger.debug("{} is new user".format(username))

    if not username_exist:
        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=password,
            email=email,
        )
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
        return JsonResponse(data)
    else:
        data = {"userName": username, "error": "Already Registered"}
        return JsonResponse(data)


def get_cars(request):
    count = CarMake.objects.filter().count()
    if count == 0:
        initiate()
    car_models = CarModel.objects.select_related('car_make')
    cars = []
    for car_model in car_models:
        cars.append({
            "CarModel": car_model.name,
            "CarMake": car_model.car_make.name,
        })
    return JsonResponse({"CarModels": cars})


def get_dealer(request, id):
    url = f"http://api:3030/fetchDealer/{id}"
    response = requests.get(url)
    dealer = response.json()

    return JsonResponse({
        "status": 200,
        "dealer": dealer
    })


@csrf_exempt
def add_review(request):
    if request.method == "POST":
        data = json.loads(request.body)

        response = requests.post(
            "http://api:3030/insert_review",
            json=data
        )

        if response.status_code == 200:
            return JsonResponse({"status": 200})

        return JsonResponse({"status": 500})

    return JsonResponse({"error": "POST method required"}, status=405)


def get_reviews(request, id):
    url = f"http://api:3030/fetchReviews/dealer/{id}"
    response = requests.get(url)

    return JsonResponse({
        "status": 200,
        "reviews": response.json()
    })


def get_dealers(request):
    response = requests.get("http://api:3030/fetchDealers")
    return JsonResponse({
        "status": 200,
        "dealers": response.json()
    })


def get_dealers_by_state(request, state):
    response = requests.get(f"http://api:3030/fetchDealers/{state}")
    return JsonResponse({
        "status": 200,
        "dealers": response.json()
    })
