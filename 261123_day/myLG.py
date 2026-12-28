# 두번째 myLG.py 문서 
# import youngTest.game          myLG.py적용
# import youngTest.game as sns   myKT.py적용
# from 파일명 import 함수명,전역이름
#from youngTest.game import maple, play, USER_NAME, USER_PWD  #권장
from youngTest import game 
import youngTest.game as sns

print(sns.USER_NAME)
print(sns.USER_PWD)

sns.maple()
sns.play()



print()
print('myKT.py문서  제주도kpc 2:56')
print('myKT.py문서  한라산kpc 2:57')

