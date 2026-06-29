import requests

api_key= input('enter your api key : ')



def pnr_status():
    

    pnr_number= input('enter your pnr number: ')

    url=(f"https://irctc1.p.rapidapi.com/api/v3/getPNRStatus")

    headers = {
        'x-rapidapi-key': api_key ,
        'x-rapidapi-host': "irctc1.p.rapidapi.com"
    }


    params={"pnrNumber" : pnr_number
    }

    response= requests.get(url, headers= headers, params=params, timeout= 3)

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError as errh:
        print(f"HTTP Error: {errh}")
        return
    except requests.exceptions.ConnectionError as errc:
        print(f"Connection Error: {errc}")
        return
    except requests.exceptions.Timeout as errt:
        print(f"Timeout Error: {errt}")
        return
    except requests.exceptions.RequestException as generr:
        print(f'General Error : {generr}')
        return
    
    info = response.json()['data']
    

    print (f'Train number : {info['TrainNo']}')
    print (f'Train Name: {info['TrainName']}')
    print (f'Date: {info['Doj']}')
    print (f'Source : {info['SourceName']}')
    print (f'Reservation Upto : {info['ReservationUptoName']}')
    print (f'Coach Class: {info['Class']}')
    print(f'total passengers: {info['PassengerCount']}')

    if info['ChartPrepared']:
        print ('Chart Prepared')
    
    else:
        print('Chart Status : Not Prepared')

    return info




def passenger_details(info):
    

    if info is None:
        print('check pnr first')
        return
    

    print('---------- PASSENGER DETAILS ----------')

    for index, i in enumerate(info['PassengerStatus'], start=1):
        print(f'Serial Number: {index}')
        print(f'Ticket Status : {i['ConfirmTktStatus']}')
        if i['Coach'] is None:
            print(f'Coach : not available')
        else:
            print(f'Coach : {i['Coach']}')
        if i['Berth'] is None:
            print(f'Berth : not available')
        else:
            print(f'Berth : {i['Berth']}')

info = None

while True:
    print('----- RAIL SATHI -----')
    print('press 1 to check your pnr status: ')
    print('press 2 to check Passenger details')
    print('press 3 to exit the programme: ')

    try:
        choice = int(input('enter your choice: '))
    except ValueError:
        print('enter a valid number from the menu')
        continue

    if choice == 1:
        info = pnr_status()
    
    elif choice ==2:
        
        passenger_details(info)
        
    elif choice ==3:
        print ('thank you visit again')
        break

    else:
        print('enter a valid choice')


    


        





