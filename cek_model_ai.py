from google import genai

client = genai.Client(api_key="AQ.Ab8RN6KuNlw75AiGI9SmCz2xgPdRXsKQWELU_eLCHyx5vfk74w")

print("--- DAFTAR MODEL YANG TERSEDIA DI AKUN ANDA ---")
for m in client.models.list():
    if "generateContent" in m.supported_actions:
        print(m.name)