from api_client import get_joke

def main():
    joke = get_joke()
    print("API Response:")
    print(joke)

if __name__ == "__main__":
    main()
