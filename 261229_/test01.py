# test01.py 
# 클래스 어노테이션


class Emp:
    number=2400  #전역변수=멤버변수=속성=property 대문자 기술 권장 NUMBER = 2400
    name='길동'   #전역변수=멤버변수=속성=property 대문자 기술 권장 NAME ='길동'  

    @classmethod
    def report(self) :
        print("@classmethod 적용된 함수 ")
        print('사용자 번호 =', self.number)
        print('사용자 이름 =', self.name)


    @classmethod  #self사용금지, 멤버필드접근X

    def inputMenu(cls):
        cls.number=input('번호입력>>> ')
        cls.name=input('이름입력>>> ')
        print()

# 클래스소속 함수의 첫번째 매개인자는  전역변수랑 소통하는 메신저역할 매개인자이름 자유롭게 지정
# 클래스소속 함수의 첫번째 매개인자를 생략하면 실행시 런타임 에러발생
    def printCount(self):
        print('사용자번호 =', self.number)
        print('사용자이름 =', self.name)


    @staticmethod  #self사용금지, 멤버필드접근X
    def squareCal(width,height): # (self,width,height)  메소드에선 안됨,
        #print(self.number)
        area = width*height
        return area 


    def inputMenu(self): 
       self.number=input('번호입력>>> ')
       self.name=input('이름입력>>> ')
       print()


    def outputMenu(self):  
        print('번호 =', self.number)
        print('이름 =', self.name)



ob = Emp()
ob.inputMenu()  
ob.outputMenu()
print()

# ob = Emp()
# result = ob.squareCal(5, 78)
# print('사각형 넓이 결과값 =', result)
# print()

# Emp.printCount()
print()
ob.outputMenu()
print()


