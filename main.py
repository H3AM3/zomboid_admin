from flask import Flask, render_template
from blueprints.main_menu import main_menu
from blueprints.menu2 import menu2_blueprint
from blueprints.web_filter import web_filter_blueprint
from vo.UpdateCheckerStatusVO import UpdateCheckerStatusVO

app = Flask(__name__)

# 각 메뉴의 Blueprint 등록 (URL prefix 지정)
app.register_blueprint(main_menu, url_prefix='/main')
app.register_blueprint(menu2_blueprint, url_prefix='/menu2')
app.register_blueprint(web_filter_blueprint)

# 플라스크 내부적으로 공유하는 애플리케이션 상태 객체 생성
app.updateCheckerStatusVO = UpdateCheckerStatusVO()


# '/' 으로 접속 시 /main으로 리다이렉트
@app.route('/')
def redirect_to_main():
    title = "title"
    return render_template('main.html', title=title), 200

# Flask 애플리케이션 실행
if __name__ == '__main__':
    # 외부 접근을 위해 0.0.0.0으로 바인딩
    app.run(host='0.0.0.0', port=5000, debug=True) 