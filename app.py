from flask import Flask,render_template,request,redirect,url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config["MYSQL_USER"] ="root"
app.config["MYSQL_PASSWORD"] ="Pallavi28@"
app.config["MYSQL_HOST"] ="localhost"
app.config["MYSQL_PORT"] =3306
app.config["MYSQL_DB"] ="appointdb"


mysql = MySQL(app)

#Signup Page
@app.route("/")
def signup():
    return render_template("signup.html")

#Home Page
@app.route("/home")
def homePage():
    return render_template("home.html")

#To Save Signup page data
@app.route("/saveSign",methods=['GET','POST'])
def saveSign():
    if request.method == "POST":
        pname = request.form['patientName']
        pemail = request.form['patientEmail']
        ppass= request.form['patientPass']

        cursor=mysql.connection.cursor()
        sql= "insert into ptable (patientName,patientEmail,patientPass) values(%s,%s,%s)"
        cursor.execute(sql,(pname,pemail,ppass))
        mysql.connection.commit()

    return redirect(url_for("homePage")) 

# Doctor Portal
@app.route("/doctorPortal")
def doctorRegister():
    return render_template("doctorPortal.html")

#Doctor Enrollment Portal
@app.route("/doctorEnroll")
def doctorEnroll():
    return render_template("doctorEnroll.html")

#To save doctor data
@app.route("/saveDoctInfo",methods=['GET','POST'])
def saveDocInfo():
    if request.method == 'POST':
        doctId = request.form['doctid']
        doctName = request.form['doctfName']
        doctEmail = request.form['doctEmail']
        doctSpec = request.form['doctSpec']
        doctPass = request.form['doctpass']

        cursor = mysql.connection.cursor()
        sql="insert into doctTable (doctid,doctfName,doctEmail,doctSpec,doctpass) values(%s,%s,%s,%s,%s)"
        cursor.execute(sql,(doctId,doctName,doctEmail,doctSpec,doctPass))
        mysql.connection.commit()

    return render_template("doctorPortal.html")   

#Appointment slot
@app.route("/appointmentSlot")
def appointmentSlot():
    return render_template("appointmentSlot.html")

# To  save doctor slot
@app.route("/saveSlot",methods=['GET','POST'])
def saveSlot():
    if request.method == "POST":
        doctName=request.form['doctName']
        doctSpec = request.form['doctSpec']
        dstart = request.form['startTime']
        dend = request.form['endTime']
        maxPatient = request.form['maxPatient']
        status = request.form['status']

        cursor=mysql.connection.cursor()
        sql = "insert into slotTable (doctName,doctSpec,startTime,endTime,maxPatient,status) values(%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(doctName,doctSpec,dstart,dend,maxPatient,status))
        mysql.connection.commit()

    return render_template("doctorPortal.html")   

#To check Slot
@app.route("/checkSch")
def checkPage():
    cursor = mysql.connection.cursor()
    cursor.execute("select * from slotTable")
    doctor = cursor.fetchall()
    mysql.connection.commit()
    return render_template("checkSchedule.html",doctor = doctor)

# Patient book slot of Doctor

@app.route("/bookSlot")
def bookSlot():
    return render_template("bookSlot.html")

@app.route("/savePatInfo",methods=['GET','POST'])
def savePatientInfr():
    if request.method == "POST":
        patName = request.form['patientName']
        pgender = request.form['gender']
        patAge = request.form['patientAge']
        patMob = request.form['patientMob']
        patEmail = request.form['patientEmail']
        patAddr = request.form['patientAddr']
        patExist = request.form['existPatient']
        patSym = request.form['patientSymp']
        patdep= request.form['patientdep']
        patDoc = request.form['doctor_id']
        patDate = request.form['patientDate']
        patTime = request.form['patientTime']
        patConsu = request.form['consultPat']

        cursor = mysql.connection.cursor()
        sql = "insert into patientTable (patientName,gender,patientAge,patientMob,patientEmail,patientAddr,existPatient,patientSymp,patientdep,doctor_id,patientDate,patientTime,consultPat) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(patName,pgender,patAge,patMob,patEmail,patAddr,patExist,patSym,patdep,patDoc,patDate,patTime,patConsu))
        mysql.connection.commit()

    return render_template("home.html")    


if __name__ == "__main__":
    app.run(debug =True)