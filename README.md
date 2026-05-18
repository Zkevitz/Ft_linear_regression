## FT_LINEAR_REGRESSION

#### Objective

*The aim of this project is to have an introduction to the basic concepts behind machine learning.
For this project, we must have to create a program that predicts the price of a car by using a linear function trained with a gradient descent algorithm.
Simple Dataset are used here but can cover anykind of tuple data

### Project

the project is composed of two programs :
* The training algorithm who take in entry the dataset and will write the output two trained number in a file (theta0/theta1) 
* The prediction programm that's gonna read the thetas files and make the calculation (prediction = theta0 + (theta1 * coef))


### Explaination 

#### 1. The prediction programm has nothing crazy (estimatePrice.py)
1. read the theta's file
    ```
        with open("theta.json") as f :
            thetaDict = json.load(f)
    ```
    2. Predict price base on hypothesis fonction : $ hθ​(x)=\theta_0​+(\theta_1 *​ x)$
        where :
        -*h$\theta$(x) is the prediction (base on x)*
        -*$\theta_0$ is the intercept or bias (theta 0)*
        -*$\theta_1$ is the slope or weight (theta 1)*
        -*$x$ is the coef/entry variable*   
        this formule means that each times we increase $x$ we grind the slope but the intercept as our origin never move

#### 2. The training programm (training.py)
1. Descent Algorithm
    big part of the job is to find value to affinate our thetas 
    the subject give us the following descent gradient formules to perform a linear regression on the data : (exemple with car price estimation)
    $$
    tmp\theta_0 = learningRate \times \frac{1}{m}
    \sum_{i=0}^{m-1}
    \left(
    estimatePrice(mileage[i]) - price[i]
    \right)
    $$
    $$
    tmp\theta_1 = learningRate \times \frac{1}{m}
    \sum_{i=0}^{m-1}
    \left(
    estimatePrice(mileage[i]) - price[i]
    \right)
    \times mileage[i]
    $$ 
    The value `learningRate` and how much time we should train our programm are not set yet  
    <br>
    `learningRate` is the value that represent error step, it define how much are we gonna adjust value at each step 

    exemple : theta_0 = 10, learningRate = 0.1
    new theta_0 = 10 - 0.1 x 2 = 9.8 
    <br>
    `ITERATIONS` second value that's not define in the subject and that we need to find by our own way 
    it represent the number of time our theta is gonna iterate trough our dataSet to be affinate 
    Usually you juste lunch a first simulation and you increase while it still converge to real expectations 
    <br>
2. Data Standardization 
    As our tuple Data are in different height order we need to standardize a part of them because of the `learningRate` and iterations value that we need to find can be very different otherwise we should use 2 different `learningRate` but the formules given seems to cover only one so basically we just standardize the coefficiant data $prediction(km) = theta0 + (theta1 * km)$ -> kilometer in our case

    the standardisation methode i used is called : Z-score normalisation
    the main goal of this is to regroup our data around 0 with the formules 
    $stadardisedData = (data - mu) / sigma$
    where : 
    - data is the data that you want to standardise
    - mu is the average of the data 
    - sigma is the type-ecart 

    in exemple : 
    if we take the first sample of our data : km,price {240000,3650}
    we want to standardise our kilometer value : 240 000
    we know (thx to numpy) that the average of our data is : np.mean(dataList) = 101066.25
    same for the sigma of our data is : np.std(dataList) = 51565.1899106445

    so for 240 000 our standardised value gonna be : 2.6943321694490683
    because : 2.6943321694490683 = (240 000 - 101066.25) / 51565.1899106445
    <br>
    Last but not least because of this standardisation of data we need to reverse this at the end of training on our thetas values 
<br>
3. How is looks in code 
    a. read data file and 
    ```
            with open(data_file) as f :
            next(f)
            for line in f : 
                km, price = line.strip().split(",")
                new_data_dict[km] = price
    ```

    b. Standardise kilometer 
    ```
        for km in data_dict.keys():
            standardised_km = (float(km) - mu) / sigma
            standardised_dict[standardised_km] = data_dict[km]
    ```

    c. Train theta 
    So basically here is the main part of the program 
    ```
    for _ in range(ITERATIONS) :

        for key in data_standarized :
            kilometer = float(key)
            price = float(data_standarized[key])

            estimation = theta0 + (theta1 * kilometer)
            error = estimation - price

            sum_error += error  
            sum_error_kilometer += error * kilometer

        tmp_theta0 = LEARNING_RATE * (1/data_size) * sum_error
        tmp_theta1 = LEARNING_RATE * (1/data_size) * sum_error_kilometer

        theta0 -= tmp_theta0
        theta1 -= tmp_theta1
    ```
    if we take the formule from the subject 
     $$
    tmp\theta_0 = learningRate \times \frac{1}{m}
    \sum_{i=0}^{m-1}
    \left(
    estimatePrice(mileage[i]) - price[i]
    \right)
    $$
    $$
    tmp\theta_1 = learningRate \times \frac{1}{m}
    \sum_{i=0}^{m-1}
    \left(
    estimatePrice(mileage[i]) - price[i]
    \right)
    \times mileage[i]
    $$ 

    the symbol $ \sum_{i=0}^{m-1}$ can be represented by a for loop going trough each data of our dataset
    the formule say that we need to calculate a sum of `estimatePrice(mileage[i]) - price[i]` for each of our data 