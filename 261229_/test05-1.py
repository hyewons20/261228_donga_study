# test05.py문서 

import pymysql
import time 

# 에러 ModuleNotFoundError: No module named 'pymysql'
# 해결 pip install  pymysql

# print("mysql은 root계정 기본")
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
    msg = "select code , name  from test "
    cursor.execute(msg)
    rows = cursor.fetchall()
    print('코드\t 이름')
    for r in rows :
        print('%4d\t %10s' %r)
        # print(r[0], r[1])
    print('전체 데이터갯수 :', len(rows) , '건')
    print()

def dbInsert():
    dcode = int(input('코드입력>>> '))
    dname = input('이름입력>>> ')
    msg = f"insert  into  test(code,name)  values( {dcode},'{dname}' )"
    cursor.execute(msg)
    conn.commit()
    print(dcode , '데이터저장 성공했습니다 ')
    print()
    time.sleep(1)


dbInsert()  #신규등록주석
dbSelect()  #모든데이터 추출 뽑아냄
