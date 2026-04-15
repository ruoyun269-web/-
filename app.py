from flask import Flask, render_template

# 初始化 Flask 應用
app = Flask(__name__)

# 將 app 賦值給 application 是為了確保某些部署環境能正確識別 WSGI 對象
application = app

@app.route('/')
def index():
    # 確保你的 index.html 位在 templates 資料夾內
    return render_template('index.html')

# 路由範例：如果你之後想增加其他頁面
@app.route('/about')
def about():
    return "這是關於頁面"

# 只有在本地電腦執行 python app.py 時才會執行以下程式碼
# 在 Vercel 環境中，這段會被自動忽略
if __name__ == '__main__':
    app.run(debug=True)