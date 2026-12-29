# test.py문서 

import pymysql
import time 

# 에러 ModuleNotFoundError: No module named 'pymysql'
# 해결 pip install  pymysql

# print("mysql 연동 test crud작업처리")
config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "1234",
    "database": "naver",
    "port": 3306,
    "charset": "utf8",
    "use_unicode": True,
}

conn = pymysql.connect(**config)
cursor = conn.cursor()


def  dbSelect():
    msg = "select code , name, from test"
    cursor.execute(msg)
    rows = cursor.fetchall()
    print('코드\t 이름')
    for r in rows :
        print('%4d\t %10s\t ' %r)
        # print(r[0], r[1], r[2], r[3], r[4])
    print('전체 데이터갯수 :', len(rows) , '건')
    print()

def dbInsert():
    dcode = int(input('코드입력>>> '))
    dname = input('이름입력>>> ')
    dsu= int(input('수량입력>>> '))
    ddan = int(input('금액입력>>> '))
    msg = f"insert  into  test(code,name,su,dan)  values({dcode},'{dname}',{dsu},{ddan})"
    cursor.execute(msg)
    conn.commit()
    print(dcode , '데이터저장 성공했습니다 ')
    print()
    time.sleep(1)
    dbSelect()  #전체 데이터 출력

# def dbDelete():
#     code = int(input("삭제할 코드 입력 : "))
#     msg = f"select * from goods where code = {code}"
#     cursor.execute(msg)
#     rows = cursor.fetchall()

#     if rows:
#         print(code, " 레코드 삭제 성공했습니다 ")
#         msg = f"delete from goods where code = {code}"
#         cursor.execute(msg)
#         conn.commit()
#     else:
#         print(code, " code 필드 데이터가 없습니다 ")

# def  dbSearch():
#     find = input('\n조회할 상품명 입력 >>> ')
#     msg = f"select code, name, su, dan, wdate from goods where name like '%{find}%' "
#     cursor.execute(msg)
#     rows = cursor.fetchall()

#     if rows :
#         pass 
#         print('코드\t 이름\t 수량\t 단가\t 날짜')
#         for r in rows :
#             print('%4d\t %10s\t %4d\t %6d\t %s' %r)
#             # print(r[0], r[1], r[2], r[3], r[4])
#     else:
#         print(find, '검색상품은 없습니다')
      
# def dbUpdate(): 
#     code = int(input("수정갱신 코드조회 입력 >>> "))
#     msg = f"select * from goods where code = {code}"
#     cursor.execute(msg)
#     rows = cursor.fetchall()
#     if rows:
#         code = int(input("수정할 코드 입력 : "))
#         name = input("수정할 상품명 입력 : ")
#         su = int(input("수정할 수량 입력 :"))
#         dan = int(input("수정할 단가 입력 :"))
#         msg = f"update goods set name='{name}', su={su}, dan = {dan} where code={code}"
#         cursor.execute(msg)
#         conn.commit()
#     else:
#         print(code , '수정갱신 데이터가 없습니다')


# while True:
#     print()
#     sel = int(input("1.신규  2.출력  3.갱신  4.삭제  5.조회  9.종료 >>> "))
#     if sel == 1:
#         dbInsert() # 신규등록 주석
#     elif sel == 2:
#         dbSelect()
#     elif sel == 3:
#         dbUpdate()
#     elif sel == 4:
#         dbDelete()
#     elif sel == 5:
#         dbSearch()
#     elif sel == 9:
#         print("프로그램을 종료합니다 ")
#         cursor.close()
#         conn.close()
#         break
dbSelect()