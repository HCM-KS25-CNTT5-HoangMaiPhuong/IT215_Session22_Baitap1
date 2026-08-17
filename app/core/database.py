import dotenv

ok = dotenv.load_dotenv()
if not ok:
    print("env is not exists")
