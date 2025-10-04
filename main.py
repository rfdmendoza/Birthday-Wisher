import smtplib
import datetime as dt
import random
import pandas


LETTERS = ["letter_1.txt", "letter_2.txt", "letter_3.txt"]
MY_EMAIL = ""
MY_PWD = ""
name = ""
email = ""
day = dt.datetime.now().day
month = dt.datetime.now().month

birthday = pandas.read_csv("birthdays.csv")

for (index,row) in birthday.iterrows():
    if row["month"] == month and row["day"] == day:
        name = row["name"]
        email = row["email"]
        letter_path = f"./letter_templates/{random.choice(LETTERS)}"
        with open(letter_path) as file:
            message = file.read()
            new_msg = message.replace("[NAME]", name)
            with  smtplib.SMTP("smtp.gmail.com", port=587) as connection:
                connection.starttls()
                connection.login(user= MY_EMAIL, password=MY_PWD)
                connection.sendmail(from_addr=MY_EMAIL, to_addrs=email,
                                    msg=f"Subject:Happy Birthday, {name}! \n\n {new_msg}")





