from openai import OpenAI



# Configure the API and key (using DeepSeek as an example)
def generate(message, gpt="pangu", temperature=0):

    if gpt == "deepseek":
        MODEL = "deepseek-chat"
        OPENAI_API_BASE = "https://api.deepseek.com"
        # Set your API key here
        OPENAI_API_KEY = deep_seek_api
        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)

    elif gpt == "openai":
        MODEL = "gpt-4o"
        OPENAI_API_BASE = "https://api.gptapi.us/v1"
        OPENAI_API_KEY = openai_api
        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)
    
    elif gpt == "pangu":
        print('Using OpenPangu model')
        MODEL="openPangu-Embedded-7B"
        OPENAI_API_BASE = 71/proxy/8818/v1"
        OPENAI_API_KEY = "EMPTY"
        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)
        
    elif gpt =="qwen":
        MODEL="qwen/qwen3-8b:free"
        OPENAI_API_BASE = "https://openrouter.ai/api/v1"
        OPENAI_API_KEY = 
        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)
    else:
        raise ValueError(f"Unsupported API provider: {gpt}")

    print('start generating')
    response = client.chat.completions.create(
        model=MODEL,
        messages=message,
        stream=False,
        temperature=temperature,
    )
    print('end generating')

    return response.choices[0].message.content


