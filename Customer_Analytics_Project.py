import pandas as pd
customer_data = {
    "Customer Name": [
        "Ahmed",
        "Mohammed",
        "Sara",
        "Mariam",
        "Omar",
        "Youssef",
        "Mona",
        "Khaled",
        "Nada",
        "Ali",
        "Hassan",
        "Fatma",
        "Mostafa",
        "Salma",
        "Abdallah"
    ],

    "Age": [
        25, 32, 28, 21, 40,
        35, 27, 45, 30, 24,
        38, 29, 33, 26, 17
    ],

    "City": [
        "Cairo",
        "Alexandria",
        "Cairo",
        "Giza",
        "Asyut",
        "Alexandria",
        "Mansoura",
        "Cairo",
        "Giza",
        "Asyut",
        "Alexandria",
        "Mansoura",
        "Cairo",
        "Giza",
        "Asyut"
    ],

    "Total Purchases": [
        15000,
        22000,
        18000,
        7000,
        30000,
        25000,
        12000,
        35000,
        16000,
        9000,
        28000,
        14000,
        20000,
        11000,
        17000
    ],

    "Number of Orders": [
        12,
        18,
        15,
        6,
        22,
        20,
        10,
        28,
        13,
        7,
        24,
        11,
        17,
        8,
        14
    ]
}
customer_data2=pd.DataFrame(customer_data,index=["the first customer","the second customer","the third customer","the fourd customer","the fifth customer","the sixth customer","the seventh customer","the eighth customer","the ninth customer","the tenth customer","the eleventh customer","the twelfth customer","the thirteenth customer","the fourteenth customer","the fifteenth customer"])
print(customer_data2)
customer_data3=customer_data2["Total Purchases"].idxmax()
print(f"the customer with the highest Purchases : {customer_data2.loc[customer_data3,"Customer Name"]}")
customer_data4=customer_data2["Total Purchases"].idxmin()
print(f"the customer with the lowest purchases : {customer_data2.loc[customer_data4,"Customer Name"]}")
print(f"the Average Purchases : {customer_data2["Total Purchases"].mean()}")
Number_of_Orders=customer_data2["Number of Orders"].idxmax()
print(f"the customer with the highest Number of Orders : {customer_data2.loc[Number_of_Orders,"Customer Name"]}")
Number_of_Orders2=customer_data2["Number of Orders"].max()
print(f"the  highest Number of Orders : {Number_of_Orders2}")
Number_of_Orders3=customer_data2["Number of Orders"].idxmin()
print(f"the customer with the lowest Number of Orders : {customer_data2.loc[Number_of_Orders3,"Customer Name"]}")
city=customer_data2["City"].value_counts()
print(f"the city with the highest Number of customers : {city.idxmax()}")
city1=customer_data2["City"].value_counts()
print(f"the city with the lowest Number of customers : {city1.idxmin()}")
data=customer_data2.sort_values(by="Total Purchases",ascending=True)
data2=customer_data2["Total Purchases"].mean()
print(customer_data2[customer_data2["Total Purchases"]> data2])
print(data)
customer_data2.to_csv("customer_data2.csv",index=True)
data.to_csv("data.csv",index=True)
