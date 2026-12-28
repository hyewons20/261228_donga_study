import ollama
import base64


# image_path ='./images/bt.png'
image_path ='./images/cook.jpg'
question = '이미지 분석해서 한글로 설명해줘'

def encode_image_to_base64(image_path):
    with open(image_path, 'rb') as image_file:
        info = base64.b64encode(image_file.read()).decode('utf-8')
        return info

base64_image = encode_image_to_base64(image_path)
response = ollama.chat(
    model = 'nemotron-3.5-bolt:e4b' ,
    messages = [
         {'role':'user', 'content':question, 'images':[base64_image]}
    ]
)

result = response['message']['content']
print(result)