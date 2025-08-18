from flask import Flask,redirect,url_for,render_template,request

app=Flask(__name__)

@app.route('/')
def  welcome():
    return render_template('index.html')

@app.route('/success/<int:score>')
def success(score):
    res = ""
    if score>=50:
        res="PASS"
    else:
        res="FAIL"
    exp={'score':score,'res':res} #using a deictonary
    return render_template('result.html',result=exp)
@app.route('/failure/<int:score>')
def failure(score):
    return 'the person has failed and the score is '+str(score)

#result checker
@app.route('/results/<int:marks>')
def results(marks):
    result=''
    if marks<50:
        result='failure'
    else:
        result='success'
    return redirect(url_for(result,score=marks))

# #result checker html page
@app.route('/submit',methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science']) #deafult will be string need to convert to float..and also here the science will be of name which is taken from the input
        maths=float(request.form['maths'])
        c=float(request.form['c'])
        datascience=float(request.form['datascience'])
        total_score=science+maths+c+datascience/4
    return redirect(url_for('success',score=total_score))

if __name__=='__main__':
    app.run(debug=True)
