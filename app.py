from flask import *
import pymysql 
import os

# initialise your app
app=Flask(__name__)
if not os.path.exists("static/images"):
    os.makedirs("static/images")

app.config["UPLOAD_FOLDER"]="static/images"

# sign up route or endpoint
@app.route("/api/signup",methods=["POST"])
def signup():
    # request inputs rom a user
    username=request.form["username"]
    email=request.form["email"]
    password=request.form["password"]
    phone=request.form["phone"]

    # connect to mysql database
    connection=pymysql.connect(host="localhost",user="mambashanice",password="",database="mamba_sokogarden_shanice")

    # create cursor
    cursor=connection.cursor()

    # sql statement to insert the records
    sql="insert into user(username,email,password,phone)values(%s,%s,%s,%s)"

    # prepare the data
    data=(username,email,password,phone)

    # execute / run
    cursor.execute(sql,data)

    # commit
    connection.commit()

    # return a response
    return jsonify({"Message":"Thank you for joining"})

    # Sign in api
    # signin route

@app.route("/api/signin",methods=["POST"])
def signin():
    # request user input 
    email=request.form["email"]
    password=request.form["password"]

#    create a connection
    connection=pymysql.connect(host="localhost",user="root",password="",database="mamba_sokogarden_shanice")

# create a cursor
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    
    # sql statement to check the user
    sql="select * from users where email=%s and password=%s"

    # prepare the data
    data=(email,password)

    # execute and run the query
    cursor.execute(sql,data)

    # response
    if cursor.rowcount==0:
        return jsonify({"Message":"Login failed"})
    else:
        user=cursor.fetchone()
        user.pop("password",None)
        return jsonify({"Message":"Login success","user":user})
# add meals api
@ app.route("/api/add_meals",methods=["POST"])
def add_meals():
    # request user data
    food_name=request.form["food_name"]
    food_description=request.form["food_description"]
    food_cost=request.form["food_cost"]
    food_photo=request.files["food_photo"]

    # extract photo name
    filename=food_photo.filename 

    photo_path=os.path.join(app.config["UPLOAD_FOLDER"],filename)
    food_photo.save(photo_path)

#    create a connection
    connection=pymysql.connect(host="localhost",user="mambashanice",password="",database="mamba_sokogarden_shanice")

    # create a cursor
    cursor=connection.cursor()

    # sql statement to insert
    sql="insert into food_details(food_name,food_description,food_cost,food_photo)values(%s,%s,%s,%s)"
    
    # prepare data
    data=(food_name,food_description,food_cost,filename)

    # execute/run
    cursor.execute(sql,data)

    # commit/save
    connection.commit()

    # response
    return jsonify({"Message":"Meal added successful"})

 # get meal api
@app.route("/api/get_meals")
def get_meals():

    # create connection to my sql database
    connection=pymysql.connect(host="localhost",user="mambashanice",password="",database="mamba_sokogarden_shanice")

    # create cursor
    cursor=connection.cursor(pymysql.cursors.DictCursor)

    # sql statement to retrieve data
    sql="select * from meal_details"

    # execute/run
    cursor.execute(sql)

    meals=cursor.fetchall()

    # return a response
    return jsonify(meals)


# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth

@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"

        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))

        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']

        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')

        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount,  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }

        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }

        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL

        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment"})



app.run(debug=True)