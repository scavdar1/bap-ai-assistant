from google import genai
client = genai.Client(api_key="AIzaSyBCFNWRkKTPO6IfVZF6HUoM9DGeolz_HRU")
print("erişilebilir apis")
for model in client.models.list():
    print(f"{model.name} {model.supported_actions}")