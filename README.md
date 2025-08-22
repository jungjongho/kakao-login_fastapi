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

### 5. 카카오 개발자 콘솔 설정

1. [카카오 개발자 사이트](https://developers.kakao.com/)에서 앱 생성
2. **플랫폼 등록**: `http://localhost:4000`
3. **카카오 로그인 활성화**
4. **Redirect URI**: `http://localhost:4000/redirect`
5. **동의항목 설정**: 닉네임, 프로필 사진, 이메일
6. **Client Secret 생성 및 활성화**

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

### KOE101 - 잘못된 앱 키
- 카카오 개발자 콘솔에서 REST API 키 확인
- .env 파일의 KAKAO_CLIENT_ID 값 검증

### Redirect URI 불일치
- 카카오 개발자 콘솔에서 `http://localhost:4000/redirect` 등록 확인

### 패키지 설치 오류
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 🔒 보안 주의사항

- ⚠️ `.env` 파일은 절대 Git에 커밋하지 마세요
- ⚠️ `KAKAO_CLIENT_SECRET`은 외부에 노출되지 않도록 주의하세요
- ⚠️ 운영 환경에서는 HTTPS를 사용하세요

## 📚 참고 자료

- [카카오 개발자 문서](https://developers.kakao.com/docs/latest/ko/kakaologin/common)
- [FastAPI 공식 문서](https://fastapi.tiangolo.com/)
- [OAuth 2.0 RFC](https://tools.ietf.org/html/rfc6749)

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 🤝 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

⭐ 이 프로젝트가 도움이 되셨다면 Star를 눌러주세요!