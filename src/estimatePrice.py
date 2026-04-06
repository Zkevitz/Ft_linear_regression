import json

thetaDict = {}

with open("theta.json") as f :
    thetaDict = json.load(f)

theta0 = thetaDict["theta0"]
theta1 = thetaDict["theta1"]

kilometer = int(input("Enter kilometer : "))

estimation = theta0 + (theta1 * kilometer)
print("Estimation : ", estimation)