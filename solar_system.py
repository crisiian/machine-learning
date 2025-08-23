import os
import requests

os.system('clear')

def get_data(endpoint):
    url = f"https://api.le-systeme-solaire.net/rest/{endpoint}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"API error: {e}")
        return None

def show_menu():
    while True:
        print("\n::: COMETS INFORMATION :::")
        print("::: SOLAR SYSTEM MENU :::")
        print("[1]. Planets")
        print("[2]. Moons")
        print("[3]. Stars")
        print("[4]. Asteroid")
        print("[5]. Comets")
        print("[6]. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            data = get_data("bodies?filter[]=isPlanet,eq,true")
            print("\n PLANETS:")
            for body in data.get("bodies", []):
                print(f"- {body.get('englishName', 'N/A')}")
        elif choice == "2":
            data = get_data("bodies?filter[]=aroundPlanet,neq,null")
            print("\n MOONS:")
            for body in data.get("bodies", []):
                print(f"- {body.get('englishName', 'N/A')}")
        elif choice == "3":
            print("\n STARS:")
            print("El sistema solar tiene una estrella principal: el Sol.")
        elif choice == "4":
            data = get_data("bodies?filter[]=isAsteroid,eq,true")
            print("\n ASTEROIDS:")
            for body in data.get("bodies", []):
                print(f"- {body.get('englishName', 'N/A')}")
        elif choice == "5":
            data = get_data("bodies?filter[]=isComet,eq,true")
            print("\n COMETS:")
            for body in data.get("bodies", []):
                print(f"- {body.get('englishName', 'N/A')}")
        elif choice == "6":
            print("Exiting... ")
            break
        else:
            print("Invalid option. Try again.")

show_menu()