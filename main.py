import requests


def dish_fetch(num):
    url = f"https://api-colombia.com/api/v1/TypicalDish/{num}"
    response = requests.get(url, timeout=10)
    return response.json()


def main():
    print("Esta es el menu de platillos tipicos de Colombia")

    Platillos = requests.get("https://api-colombia.com/api/v1/TypicalDish", timeout=10).json()

    for plato in Platillos:
        print(f"  {plato['id']}. {plato['name']}")

    num = int(input("¿Que numero de platillo te interesa o quieres proba?: "))
    plato = dish_fetch(num)
    print(plato)


if __name__ == "__main__":
    main()