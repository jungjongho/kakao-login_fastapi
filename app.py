import os
import requests
from fastapi import FastAPI, Request, HTTPException, Query
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from dotenv import load_dotenv
import uvicorn

# 환경변수 로드
load_dotenv()

# FastAPI 앱 초기화
app = FastAPI(
    title="카카오 로그인 API",
    description="Python FastAPI로 구현한 카카오 로그인 서비스",
    version="1.0.0"
)

# 세션 미들웨어 추가
app.add_middleware(
    SessionMiddleware, 
    secret_key=os.getenv('FLASK_SECRET_KEY', 'your-secret-key-here')
)

# 템플릿 설정
templates = Jinja2Templates(directory="templates")

# 카카오 API 설정
KAKAO_CLIENT_ID = os.getenv('KAKAO_CLIENT_ID')
KAKAO_CLIENT_SECRET = os.getenv('KAKAO_CLIENT_SECRET')
DOMAIN = os.getenv('DOMAIN', 'http://localhost:4000')
REDIRECT_URI = f"{DOMAIN}/redirect"

# 카카오 API 엔드포인트
KAUTH_HOST = "https://kauth.kakao.com"
KAPI_HOST = "https://kapi.kakao.com"

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """메인 페이지"""
    user_info = request.session.get('user_info')
    return templates.TemplateResponse("index.html", {"request": request, "user_info": user_info})

@app.get("/login")
async def login():
    """카카오 로그인 시작"""
    # 카카오 인증 URL 생성
    kakao_auth_url = (
        f"{KAUTH_HOST}/oauth/authorize"
        f"?response_type=code"
        f"&client_id={KAKAO_CLIENT_ID}"
        f"&redirect_uri={REDIRECT_URI}"
        f"&scope=profile_nickname,profile_image,account_email"
    )
    return RedirectResponse(url=kakao_auth_url)

@app.get("/redirect")
async def kakao_redirect(request: Request, code: str = Query(None)):
    """카카오 로그인 콜백"""
    try:
        # 인가 코드 확인
        if not code:
            raise HTTPException(status_code=400, detail="인가 코드가 없습니다.")

        # 액세스 토큰 요청
        token_data = {
            'grant_type': 'authorization_code',
            'client_id': KAKAO_CLIENT_ID,
            'client_secret': KAKAO_CLIENT_SECRET,
            'redirect_uri': REDIRECT_URI,
            'code': code
        }

        token_response = requests.post(
            f"{KAUTH_HOST}/oauth/token",
            data=token_data,
            headers={'Content-Type': 'application/x-www-form-urlencoded'}
        )

        if token_response.status_code != 200:
            raise HTTPException(status_code=400, detail="토큰 발급 실패")

        token_info = token_response.json()
        access_token = token_info.get('access_token')

        # 사용자 정보 요청
        user_response = requests.get(
            f"{KAPI_HOST}/v2/user/me",
            headers={'Authorization': f'Bearer {access_token}'}
        )

        if user_response.status_code != 200:
            raise HTTPException(status_code=400, detail="사용자 정보 조회 실패")

        user_info = user_response.json()
        
        # 세션에 정보 저장
        request.session['access_token'] = access_token
        request.session['user_info'] = {
            'id': user_info.get('id'),
            'nickname': user_info.get('kakao_account', {}).get('profile', {}).get('nickname'),
            'profile_image': user_info.get('kakao_account', {}).get('profile', {}).get('profile_image_url'),
            'email': user_info.get('kakao_account', {}).get('email')
        }

        # 로그인 완료 후 메인 페이지로 이동
        return RedirectResponse(url="/?login=success", status_code=302)

    except HTTPException:
        raise
    except Exception as e:
        print(f"로그인 처리 중 오류: {e}")
        raise HTTPException(status_code=500, detail="로그인 처리 중 오류가 발생했습니다.")

@app.get("/profile")
async def profile(request: Request):
    """사용자 프로필 정보 조회"""
    if 'access_token' not in request.session:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")

    try:
        response = requests.get(
            f"{KAPI_HOST}/v2/user/me",
            headers={'Authorization': f'Bearer {request.session["access_token"]}'}
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise HTTPException(status_code=400, detail="사용자 정보 조회 실패")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/logout")
async def logout(request: Request):
    """로그아웃"""
    try:
        if 'access_token' in request.session:
            # 카카오 로그아웃 API 호출
            response = requests.post(
                f"{KAPI_HOST}/v1/user/logout",
                headers={'Authorization': f'Bearer {request.session["access_token"]}'}
            )
            print(f"카카오 로그아웃 응답: {response.status_code}")

        # 세션 정리
        request.session.clear()
        return RedirectResponse(url="/", status_code=302)

    except Exception as e:
        print(f"로그아웃 중 오류: {e}")
        request.session.clear()
        return RedirectResponse(url="/", status_code=302)

@app.get("/unlink")
async def unlink(request: Request):
    """연결 끊기"""
    try:
        if 'access_token' not in request.session:
            raise HTTPException(status_code=401, detail="로그인이 필요합니다.")

        response = requests.post(
            f"{KAPI_HOST}/v1/user/unlink",
            headers={'Authorization': f'Bearer {request.session["access_token"]}'}
        )

        request.session.clear()
        
        if response.status_code == 200:
            return {"message": "연결이 해제되었습니다."}
        else:
            raise HTTPException(status_code=400, detail="연결 해제 실패")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # 환경변수 검증
    print(f"🔑 KAKAO_CLIENT_ID: {KAKAO_CLIENT_ID[:10] if KAKAO_CLIENT_ID else 'None'}...")
    print(f"🔐 KAKAO_CLIENT_SECRET: {'*' * len(KAKAO_CLIENT_SECRET) if KAKAO_CLIENT_SECRET else 'None'}")
    
    if not KAKAO_CLIENT_ID or not KAKAO_CLIENT_SECRET:
        print("⚠️  경고: 카카오 API 키가 설정되지 않았습니다!")
        print("   .env 파일에서 KAKAO_CLIENT_ID와 KAKAO_CLIENT_SECRET을 설정하세요.")
    
    print(f"🚀 FastAPI 서버가 {DOMAIN}에서 시작됩니다...")
    uvicorn.run(
        "app:app", 
        host="0.0.0.0", 
        port=4000, 
        reload=True
    )