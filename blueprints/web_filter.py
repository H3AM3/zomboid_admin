from flask import Flask, request, Blueprint, render_template, session

web_filter_blueprint = Blueprint('web_filter', __name__)

app = Flask(__name__)

@app.before_request
def before_request_func():
    param = request.args.get('param')  # URL 쿼리 파라미터 'param'의 값 가져오기

    # 파라미터 검증 예시
    if not param or param != 'expected_value':
        return render_template('main.html')

    # 요청한 URL에서 경로를 가져오기
    path = request.path
    if path == '/' or path == '/main':
        pass  # 메인 페이지는 통과

    # 세션 변수를 가져오기
    session_variable = session.get('session_variable')
    if session_variable:
        pass  # 세션 변수가 있으면 사용
    # 세션 변수가 없으면 생성
    else:
        session['session_variable'] = 'default_value'
    
    #클라이언트 ip 주소 가져오기
    client_ip = request.remote_addr