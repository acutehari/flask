from flask import Flask,redirect,url_for

app=Flask(__name__)

@app.route('/')
def  welcome():
    return 'welcome to learning flask'

@app.route('/success/<int:score>')
def success(score):
    return 'the person has passed and the score is '+str(score)

@app.route('/failure/<int:score>')
def failure(score):
    return 'the person has failed and the score is '+str(score)

#result checker
@app.route('/results/<int:score>')
def results(score):
    result=''
    if score<50:
        result='failure'
    else:
        result='success'
    return redirect(url_for(result,score=score))

if __name__=='__main__':
    app.run(debug=True)
