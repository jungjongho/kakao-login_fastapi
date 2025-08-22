# 🔐 Python FastAPI 카카오 로그인

Python FastAPI를 사용해서 구현한 카카오 로그인 서비스입니다.

## ✨ 주요 기능

- ✅ 카카오 계정으로 로그인/로그아웃
- ✅ 사용자 정보 조회 (닉네임, 프로필 이미지, 이메일)
- ✅ 계정 연결 해제
- ✅ 세션 관리
- ✅ 자동 API 문서 생성

## 🛠️ 기술 스택

- **Backend**: Python FastAPI
- **Frontend**: HTML + Jinja2 템플릿
- **인증**: 카카오 OAuth 2.0
- **환경관리**: python-dotenv

## 🚀 빠른 시작

### 1. 저장소 클론
```bash
git clone <repository-url>
cd kakao-login
```

### 2. 가상환경 설정
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate  # Windows
```

### 3. 패키지 설치
```bash
pip install -r requirements.txt
```

### 4. 환경변수 설정
```bash
# .env_example을 .env로 복사
cp .env_example .env

# .env 파일을 열어서 실제 값으로 수정
# KAKAO_CLIENT_ID=실제_REST_API_키
# KAKAO_CLIENT_SECRET=실제_클라이언트_시크릿
# FLASK_SECRET_KEY=임의의_긴_문자열
```

### 5. 카카오 개발자 콘솔 설정 (상세 가이드)

#### 5-1. 카카오 개발자 계정 준비
1. [카카오 개발자 사이트](https://developers.kakao.com/) 접속
2. 카카오 계정으로 로그인
3. 개발자 등록 (처음 사용하는 경우)

#### 5-2. 애플리케이션 생성
1. **"내 애플리케이션"** 메뉴 클릭
2. **"애플리케이션 추가하기"** 버튼 클릭
3. 필수 정보 입력:
   - **앱 이름**: `카카오로그인테스트` (원하는 이름)
   - **사업자명**: 개인 또는 회사명
4. **"저장"** 클릭

#### 5-3. 앱 키 확인 및 복사
1. 생성된 앱 클릭하여 상세 페이지 진입
2. **"앱 키"** 섹션에서 다음 키 확인:
   - **REST API 키**: `예) 696cf654b2dc1487a81ed5c42c20682d`
   - 이 값을 `.env` 파일의 `KAKAO_CLIENT_ID`에 입력

#### 5-4. 플랫폼 등록
1. 좌측 메뉴에서 **"플랫폼"** 클릭
2. **"Web 플랫폼 등록"** 클릭
3. **사이트 도메인** 입력: `http://localhost:4000`
4. **"저장"** 클릭

#### 5-5. 카카오 로그인 활성화
1. 좌측 메뉴에서 **"카카오 로그인"** 클릭
2. **"활성화 설정"**을 **ON**으로 변경
3. **"Redirect URI 등록"** 섹션에서:
   - **"Redirect URI"** 입력: `http://localhost:4000/redirect`
   - **"저장"** 클릭

#### 5-6. 동의항목 설정
1. **"카카오 로그인"** → **"동의항목"** 탭 클릭
2. 다음 항목들 설정:
   - **✅ 닉네임**: **필수 동의**로 설정
   - **✅ 프로필 사진**: **선택 동의**로 설정
   - **✅ 카카오계정(이메일)**: **필수 동의**로 설정
3. **"저장"** 클릭

#### 5-7. Client Secret 생성 (필수)
1. 좌측 메뉴에서 **"보안"** 클릭
2. **"Client Secret"** 섹션에서:
   - **"코드 생성"** 버튼 클릭
   - 생성된 코드 복사: `예) Kep3WLHDH6c1LsXYLyjgj4TFI9wlN4cT`
   - **"활성화"** 상태로 변경 (중요!)
3. 이 값을 `.env` 파일의 `KAKAO_CLIENT_SECRET`에 입력

#### 5-8. 설정 완료 확인
다음 항목들이 모두 설정되었는지 확인:
- ✅ 앱 생성 완료
- ✅ REST API 키 확인
- ✅ 플랫폼 등록: `http://localhost:4000`
- ✅ 카카오 로그인 활성화
- ✅ Redirect URI: `http://localhost:4000/redirect`
- ✅ 동의항목 설정: 닉네임(필수), 프로필사진(선택), 이메일(필수)
- ✅ Client Secret 생성 및 활성화

#### 🚨 자주하는 실수들
- **Client Secret을 생성만 하고 활성화하지 않는 경우**
- **Redirect URI에 끝에 `/`를 추가하는 경우** (정확히 `/redirect`로 끝나야 함)
- **플랫폼 도메인과 실제 실행 포트가 다른 경우**
- **동의항목을 설정하지 않는 경우**

### 6. 서버 실행
```bash
python app.py
```

### 7. 접속
- **웹 애플리케이션**: http://localhost:4000
- **API 문서 (Swagger)**: http://localhost:4000/docs
- **API 문서 (ReDoc)**: http://localhost:4000/redoc

## 📁 프로젝트 구조

```
kakao-login/
├── app.py              # 메인 애플리케이션
├── requirements.txt    # 패키지 의존성
├── .env_example       # 환경변수 예시 파일
├── .env               # 환경변수 (Git 제외)
├── .gitignore         # Git 제외 파일
├── README.md          # 프로젝트 설명
├── templates/
│   └── index.html     # 프론트엔드 템플릿
└── venv/              # 가상환경 (Git 제외)
```

## 🔧 API 엔드포인트

| 메서드 | 엔드포인트 | 설명 |
|--------|------------|------|
| GET | `/` | 메인 페이지 |
| GET | `/login` | 카카오 로그인 시작 |
| GET | `/redirect` | 카카오 로그인 콜백 |
| GET | `/profile` | 사용자 프로필 조회 |
| GET | `/logout` | 로그아웃 |
| GET | `/unlink` | 계정 연결 해제 |

## 🛠️ 트러블슈팅

### 자주 발생하는 오류와 해결방법

#### 1. KOE101 - 잘못된 앱 키
```
오류 메시지: "KOE101 잘못된 앱 키를 사용한 경우"
```
**해결방법:**
1. 카카오 개발자 콘솔 → 내 애플리케이션 → [앱 선택] → 앱 키
2. **REST API 키** 값을 정확히 복사했는지 확인
3. `.env` 파일의 `KAKAO_CLIENT_ID` 값 재확인
4. 공백이나 특수문자가 들어가지 않았는지 확인

#### 2. KOE006 - Client Secret 오류
```
오류 메시지: "Client Secret이 일치하지 않습니다"
```
**해결방법:**
1. 카카오 개발자 콘솔 → 보안 → Client Secret
2. **"활성화" 상태**인지 확인 (가장 흔한 실수!)
3. 새로운 Client Secret 재생성
4. `.env` 파일에 새로운 값 업데이트

#### 3. KOE320 - Redirect URI 불일치
```
오류 메시지: "redirect_uri가 등록되지 않은 uri입니다"
```
**해결방법:**
1. 카카오 개발자 콘솔 → 카카오 로그인 → Redirect URI
2. 정확한 URI 확인: `http://localhost:4000/redirect`
3. **끝에 `/` 없음** 주의
4. **포트 번호 일치** 확인 (4000번)
5. **프로토콜 일치** 확인 (http://)

#### 4. 동의항목 관련 오류
```
오류: 사용자 정보를 가져올 수 없음
```
**해결방법:**
1. 카카오 개발자 콘솔 → 카카오 로그인 → 동의항목
2. 다음 항목들이 설정되어 있는지 확인:
   - 닉네임: 필수 동의
   - 프로필 사진: 선택 동의
   - 카카오계정(이메일): 필수 동의
3. 변경 후 **저장** 버튼 클릭

#### 5. 패키지 설치 오류
```
ModuleNotFoundError: No module named 'fastapi'
```
**해결방법:**
```bash
# 가상환경 활성화 확인
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate  # Windows

# 패키지 재설치
pip install --upgrade pip
pip install -r requirements.txt
```

#### 6. 포트 충돌 오류
```
OSError: [Errno 48] Address already in use
```
**해결방법:**
```bash
# 4000번 포트 사용 중인 프로세스 확인
lsof -i :4000

# 프로세스 종료 (PID 확인 후)
kill -9 <PID>

# 또는 다른 포트 사용
uvicorn app:app --port 8000
```

#### 7. .env 파일을 읽지 못하는 경우
```
환경변수 값이 None으로 출력됨
```
**해결방법:**
1. `.env` 파일이 `app.py`와 같은 디렉터리에 있는지 확인
2. `.env` 파일 형식 확인:
   ```
   KAKAO_CLIENT_ID=값
   KAKAO_CLIENT_SECRET=값
   # 등호(=) 앞뒤 공백 없음
   # 문자열을 따옴표로 감싸지 않음
   ```
3. `python-dotenv` 패키지 설치 확인:
   ```bash
   pip install python-dotenv
   ```

#### 8. 세션 관련 오류
```
AttributeError: 'Request' object has no attribute 'session'
```
**해결방법:**
1. `SessionMiddleware`가 추가되었는지 확인
2. `python-multipart` 패키지 설치:
   ```bash
   pip install python-multipart
   ```
3. 브라우저 쿠키 및 캐시 삭제

### 디버깅 팁

#### 서버 시작 시 환경변수 확인
서버 시작할 때 다음과 같은 로그가 출력되어야 합니다:
```
🔑 KAKAO_CLIENT_ID: 696cf654b2...
🔐 KAKAO_CLIENT_SECRET: ********************************
🚀 FastAPI 서버가 http://localhost:4000에서 시작됩니다...
```

#### API 문서로 테스트
- Swagger UI: http://localhost:4000/docs
- ReDoc: http://localhost:4000/redoc
- 각 엔드포인트를 개별적으로 테스트 가능

#### 로그 확인
터미널에서 실시간 로그를 확인하여 어느 단계에서 문제가 발생하는지 파악:
```bash
# 상세 로그와 함께 실행
uvicorn app:app --host 0.0.0.0 --port 4000 --reload --log-level debug
```

## 🔒 보안 주의사항

- ⚠️ `.env` 파일은 절대 Git에 커밋하지 마세요
- ⚠️ `KAKAO_CLIENT_SECRET`은 외부에 노출되지 않도록 주의하세요
- ⚠️ 운영 환경에서는 HTTPS를 사용하세요

## 📚 참고 자료

- [카카오 개발자 문서](https://developers.kakao.com/docs/latest/ko/kakaologin/common)
- [FastAPI 공식 문서](https://fastapi.tiangolo.com/)
- [OAuth 2.0 RFC](https://tools.ietf.org/html/rfc6749)

---

⭐ 이 프로젝트가 도움이 되셨다면 Star를 눌러주세요!