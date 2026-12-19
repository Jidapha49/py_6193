# def main():
#     print("Hello from py-b!")


# if __name__ == "__main__":
#     main()


from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def home():
    return {"message": "Hello from py-b!"}


@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello {name} from py-b!"}