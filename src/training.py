import json
from typing import Final
from visualizer import visualizer
import numpy as np

LEARNING_RATE : Final = 0.01
ITERATIONS : Final = 15
data : dict = {}

def dataStandarization(data_dict: dict) -> dict:
    """
    Standardise les kilomètres (valeurs)
    data_dict : {km: prix}
    mu : moyenne des kilomètres
    sigma : variance des kilomètres (ecart-type)
    retourne un nouveau dictionnaire : {prix: km_normalisé}
    """
    global data
    km_values = data["npArrayKm"]
    data["mu"] = mu =  np.mean(km_values)
    data["sigma"] = sigma = np.std(km_values)

    standardised_dict = {}
    for km in data_dict.keys():
        standardised_km = (float(km) - mu) / sigma
        standardised_dict[standardised_km] = data_dict[km]
    return standardised_dict

def reverseStandarization(theta0 : float, theta1 : float, data_dict : dict) -> dict:
    """
    Reverse standardisation
    recalcule les thetas standardisés en non standardisés
    """
    mu = data["mu"]
    sigma = data["sigma"]

    real_theta0 = theta0 - (theta1 * mu / sigma)
    real_theta1 = theta1 / sigma
    return real_theta0, real_theta1

def calculateTheta(data_standarized : dict) : 
    theta0 : float = 0.0
    theta1 : float = 0.0
    sum_error = 0
    sum_error_kilometer = 0
    data_size = len(data["data"])
    
    for _ in range(ITERATIONS) :

        for key in data_standarized :
            kilometer = float(key)
            price = float(data_standarized[key])
            #print('kilometer : ', kilometer)
            #print("price : ", price)

            estimation = theta0 + (theta1 * kilometer)
            error = estimation - price

            sum_error += error  
            sum_error_kilometer += error * kilometer
            #print("sum_error : ", sum_error, "sum error km : ", sum_error_kilometer)

        tmp_theta0 = LEARNING_RATE * (1/data_size) * sum_error
        tmp_theta1 = LEARNING_RATE * (1/data_size) * sum_error_kilometer

        theta0 -= tmp_theta0
        theta1 -= tmp_theta1
    return theta0, theta1

def loadData(data_file : str = "data.csv") :
    new_data_dict = {}
    try :   
        with open(data_file) as f :
            next(f)
            for line in f : 
                km, price = line.strip().split(",")
                new_data_dict[km] = price

    except FileNotFoundError : 
        print("data.csv not found")

    except Exception as e :
        print("Error during file operation : ",e)

    return new_data_dict

def initTraining() :
    theta0 = 0.0
    theta1 = 0.0
    global data_size
    data["data"] = loadData()
    data["size"] = len(data["data"])

    data["npArrayKm"] = np.array([float(k) for k in data["data"].keys()])
    data["npArrayPrice"] = np.array([float(v) for v in data["data"].values()])
    data["dataStandarized"] = dataStandarization(data["data"])

    theta0, theta1 = calculateTheta(data["dataStandarized"])
    theta0, theta1 = reverseStandarization(theta0, theta1, data["data"])

    with open("theta.json", "w") as f :
        json.dump({"theta0": theta0, "theta1": theta1}, f)

    m, b = np.polyfit(data["npArrayKm"], data["npArrayPrice"], 1)
    print("polyfit : ", m, b)
    visualizer.plot(data["npArrayKm"], data["npArrayPrice"], theta0, theta1, visualizer.GraphType.POINT)

if __name__ == "__main__":
    initTraining()