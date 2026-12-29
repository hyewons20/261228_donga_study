# test04.py 명세서

Streamlit으로 만든 회사 소개 및 위젯 실습 웹앱입니다. 왼쪽 사이드바에서 메뉴를 고르면 오른쪽 화면이 바뀝니다.

- **처음 보시는 분**: 1 → 2 → 3장 순서로 읽으면 동작을 이해할 수 있습니다.
- **수정할 개발자**: 4장(구조), 5장(화면별 명세), 6장(수정 방법)을 보세요.

> 다이어그램은 Mermaid로 작성했습니다. GitHub에서는 바로 보이고, VS Code에서 그림이 안 보이면 Mermaid 미리보기 확장을 설치하세요.

## 1. 실행 방법

이미지 경로가 `./images/...`이므로 반드시 `261229_` 폴더에서 실행합니다.

```
cd 261229_
streamlit run test04.py
```

| 필요한 것 | 용도 |
|---|---|
| `streamlit` | 웹 화면 |
| `pandas`, `numpy` | 지도에 찍을 좌표 데이터 |
| `Pillow` (`PIL`) | 이미지 열기, 크기 조절 |
| `images/main_4.jpg` | 인사말 화면 이미지 |
| `images/scuba.mp4` | 동영상 화면 영상 |

## 2. 전체 도식표

메뉴 이름 하나에 함수 하나가 연결되어 있습니다.

```mermaid
flowchart LR
    U([사용자]) --> S["사이드바<br/>메뉴 선택"]
    S --> M{"MENU<br/>메뉴이름 → 함수"}
    subgraph A["회사 소개"]
        P1["인사말<br/>page_greeting"]
        P2["회사연혁<br/>page_history"]
        P3["이용안내<br/>page_guide"]
    end
    subgraph B["위젯 실습"]
        P4["정보입력<br/>page_input"]
        P5["항목선택<br/>page_select"]
        P6["동영상<br/>page_media"]
        P7["데이터<br/>page_data"]
    end
    M --> P1
    M --> P2
    M --> P3
    M --> P4
    M --> P5
    M --> P6
    M --> P7
```

### 알아둘 용어

| 용어 | 뜻 |
|---|---|
| 위젯 | 입력창, 버튼, 라디오처럼 사용자가 조작하는 화면 부품 |
| 사이드바 | 화면 왼쪽의 메뉴 영역 (`st.sidebar`) |
| 재실행(rerun) | 위젯을 조작할 때마다 Streamlit이 `test04.py`를 **처음부터 끝까지 다시 실행**하는 것 |
| 딕셔너리 | `이름: 값` 쌍을 모아 둔 파이썬 자료형. `MENU`가 여기에 해당 |

## 3. 시퀀스 다이어그램 (동작 순서)

위에서 아래로 시간이 흐릅니다. 실선은 요청, 점선은 응답입니다.

### 3-1. 첫 접속과 메뉴 이동

```mermaid
sequenceDiagram
    actor U as 사용자
    participant B as 브라우저
    participant S as Streamlit 서버
    participant A as test04.py
    participant P as page_ 함수

    U->>B: 주소 접속
    B->>S: 화면 요청
    S->>A: 처음부터 실행
    A->>A: 사이드바 표시 (기본값 인사말)
    A->>P: MENU["인사말"]() 호출
    P-->>B: 인사말 화면 표시 (서버 경유)

    U->>B: "회사연혁" 선택
    B->>S: 바뀐 메뉴 값 전달
    S->>A: 처음부터 다시 실행
    A->>A: menu = "회사연혁"
    A->>P: MENU["회사연혁"]() 호출
    P-->>B: 회사연혁 화면 표시 (서버 경유)
```

### 3-2. 값 입력과 초기화

```mermaid
sequenceDiagram
    actor U as 사용자
    participant S as Streamlit 서버
    participant A as test04.py

    Note over U,A: 정보입력 화면
    U->>S: 이름 입력 후 Enter
    S->>S: 이름 값 보관
    S->>A: 다시 실행
    A-->>U: "입력된 이름" 표시

    U->>S: 다른 메뉴 선택
    S->>A: 다시 실행
    A-->>U: 다른 화면 표시
    S->>S: 화면에서 사라진 이름 값 삭제

    U->>S: 정보입력으로 복귀
    S->>A: 다시 실행
    A-->>U: 빈 이름 입력창 표시
```

입력값은 파일이나 DB에 저장되지 않습니다. "저장처리" 버튼도 현재는 모양만 있고 저장 기능이 없습니다.

## 4. 클래스 다이어그램 (코드 구조)

> **주의**: `test04.py`에는 `class`가 없습니다. 아래 그림은 상수와 함수를 역할별로 묶어 클래스 모양으로 나타낸 것이며, 상자 이름은 실제 코드에 없습니다.

```mermaid
classDiagram
    direction TB
    class Main["메인 실행부"] {
        <<module>>
        +dict MENU
        +str menu
        +st.set_page_config()
        +st.sidebar 구성
        +MENU[menu]() 실행
    }
    class Info["회사 정보"] {
        <<상수>>
        +str COMPANY
        +str CEO
        +list HISTORY
    }
    class Company["회사 소개 화면"] {
        <<함수 묶음>>
        +page_greeting()
        +page_history()
        +page_guide()
    }
    class Widget["위젯 실습 화면"] {
        <<함수 묶음>>
        +page_input()
        +page_select()
        +page_media()
        +page_data()
    }
    class Lib["외부 라이브러리"] {
        <<library>>
        streamlit
        pandas
        numpy
        PIL.Image
    }
    Main --> Company : 호출
    Main --> Widget : 호출
    Main ..> Info : COMPANY 사용
    Company ..> Info : 사용
    Main ..> Lib : 사용
    Company ..> Lib : 사용
    Widget ..> Lib : 사용
```

실선 화살표는 함수 호출, 점선 화살표는 값이나 기능을 가져다 쓰는 관계입니다.

## 5. 화면별 명세

모든 `page_` 함수는 매개변수와 반환값이 없고, 화면에 직접 출력합니다.

| 메뉴 | 함수 | 화면 내용 | 사용하는 자료 |
|---|---|---|---|
| 인사말 (기본) | `page_greeting()` | 메인 이미지(650×250), 대표 인사말 | `COMPANY`, `CEO`, `main_4.jpg` |
| 회사연혁 | `page_history()` | 연도와 내용을 2단으로 반복 출력 | `HISTORY` |
| 이용안내 | `page_guide()` | 메뉴 설명, 초기화 주의 문구 | 없음 |
| 정보입력 | `page_input()` | 이름, 나이(문자/숫자 1~100), 메시지, 파일 업로드, 버튼, 알림 문구 | 없음 |
| 항목선택 | `page_select()` | 체크박스, 라디오, 셀렉트박스, 멀티셀렉트, 슬라이더 | 없음 |
| 동영상 | `page_media()` | 동영상 재생 | `scuba.mp4` |
| 데이터 | `page_data()` | JSON, 주가 지표 2개, 지도 | 코드 안의 예시 값, 난수 좌표 500개 |

## 6. 수정 방법

| 하고 싶은 일 | 고칠 곳 |
|---|---|
| 회사명, 대표명 변경 | `COMPANY`, `CEO` (브라우저 탭 제목은 `st.set_page_config`에서 따로 변경) |
| 연혁 추가 | `HISTORY`에 `("연도", "내용")` 추가, 최신순 |
| 인사말 문구 변경 | `page_greeting()` |
| 새 메뉴 추가 | 아래 순서 참고 |

**새 메뉴 추가 순서**

1. `page_contact()`처럼 `page_`로 시작하는 함수를 만듭니다.
2. `MENU`에 `"오시는길": page_contact,`를 추가합니다. 사이드바에는 자동으로 나타납니다.
3. `page_guide()`의 메뉴 설명과 이 문서의 2, 4, 5장을 함께 고칩니다.

## 7. 현재 한계

- 회사명, 대표명, 연혁, 주가는 **예시 값**입니다. 공개 전에 실제 내용으로 바꿔야 합니다.
- 메뉴를 옮기면 입력값이 초기화됩니다. 유지하려면 `st.session_state`에 따로 저장하는 코드가 필요합니다.
- 지도 좌표는 난수라서 데이터 화면이 다시 실행될 때마다 바뀝니다.
