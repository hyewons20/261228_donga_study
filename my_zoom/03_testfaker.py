#해결 pip install~~~  ModuleNotFoundError: No module named 'qrcode'
#해결 pip install~~~  ModuleNotFoundError: No module named 'cv2'
#해결 pip install~~~  ModuleNotFoundError: No module named 'PIL'
#해결 pip install faker

from faker import Faker

print('faker실습')
my = Faker()

for k in range(10):
    print(my.name())
    
print()
for k in range(10):
    print(my.ipv4_private())
print()    
    
data = Faker('ko_KR')
for k in range(10):
    print(data.name())
    
print()
for k in range(20):
    print(data.address())    
