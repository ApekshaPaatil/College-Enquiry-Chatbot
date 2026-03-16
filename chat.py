git add .from flask import *
from flask_mysqldb import MySQL 
import re
from datetime import datetime
import MySQLdb.cursors
from fpdf import FPDF
date=datetime.now()

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'mysql'
app.config['MYSQL_DB'] = 'college_enquiry'


mysql = MySQL(app)
app.secret_key = "Gapu" #gayuApuu


# Welcome message
welcome_message = "\nWelcome to Our College Enquiry Chatbot! How may I assist you today?"

@app.route('/')
def index():
    if session['loggedin'] == True:
        return render_template('index1.html')
    else:
        return render_template('login.html')
    return render_template('index1.html')

@app.route('/chat', methods=['POST'])
def college_chatbot():
    message = request.form['message']
    response = {'message': ''}
    
    if any(word in message.lower() for word in ["hi", "hello", "hii"]):
        response['message'] = welcome_message
        response['message'] += "\n\nHere are some topics you can inquire about:\n Enter numbers for detail information"
        categories = fetch_categories()
        for category in categories:
            response['message'] += f"\n {category[0]} : {category[1]}"
            # print()
    elif message.isdigit():
        choice = int(message)
        categories_count = len(fetch_categories())
        if choice == 0:
            categories = fetch_categories()
            for category in categories:
                response['message'] += f"\n {category[0]} : {category[1]}"
            response['message'] += "\nEnter Correct numbers for detail information:"
            # categories = fetch_categories()
        elif choice >= 1 and choice <= categories_count:
            response['message'] = fetch_info(choice)
        else:
            response['message'] = "Invalid choice. Please select a valid option. Enter 0(zero) for geting Menu"
    else:
        response['message'] = "Sorry, I didn't understand that. Please provide a valid input OR Enter 0(zero) for geting Menu"

    return jsonify(response)

def fetch_categories():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, category FROM chatbot_responses")
    categories = cursor.fetchall()
    return categories


def fetch_info(choice):
    id=choice
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT answer FROM chatbot_responses WHERE id=%s", (id,))
    result=cursor.fetchall()

    if result:
        return result[0][0]
    else:
        return "Sorry, information for this category is not available."


@app.route('/registration', methods=['GET','POST'])
def registration():
    msg=''
    if request.method == "POST" and 'username' in request.form and 'email' in request.form and 'phone' in request.form  and 'address' in request.form and  'password' in request.form and 'confirm_password' and 'intr_course' and 'pre_degree' and 'previous_colg'  and 'cet_score' in request.form:
        details=request.form
        session['username']=details['username']
        session['email']=details['email']
        session['phone']=details['phone']
        session['address']=details['address']
        session['password']=details['password']
        session['confirm_password']=details['confirm_password']
        session['intr_course']=details['intr_course']
        session['pre_degree']=details['pre_degree']
        session['previous_colg']=details['previous_colg']
        session['cet_score']=details['cet_score']

        username=session["username"]
        email=session["email"]
        phone=session["phone"]
        address=session["address"]
        password=session["password"]        
        confirm_password=session["confirm_password"]
        intr_course=session["intr_course"]
        pre_degree=session["pre_degree"]
        previous_colg=session["previous_colg"]        
        cet_score=session["cet_score"]


        cursor=mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM college_enquiry.registration WHERE username=%s AND password=%s',(username, password))
        data=cursor.fetchone()
        if data:
            msg="Account Already Exists !!"
        elif  not username or not email or not phone  or not address or not password or not confirm_password:
            msg="Please Fill Out The Form !!"
        elif not re.match(r'[0-9]+',phone):
            msg = 'Mobile No must contain only  numbers !'
        else:

            cursor.execute('INSERT INTO college_enquiry.registration VALUES(%s , %s, %s, %s, %s, %s,%s, %s, %s, %s,null)',(username,email,phone,address,password,confirm_password,intr_course,pre_degree,previous_colg,cet_score))
            mysql.connection.commit()
            msg='You have Successfully Registered'
            return redirect (url_for('login'))
        # return f"<script>alert('{msg}');</script>"
        session['msg'] = msg
        return redirect(url_for('registration'))
    elif request.method == 'POST':
        msg = 'Please fill out the form !'
    return render_template('registration.html',msg=msg)


# @app.route('/success',methods=['POST'])
# def success():
#     return render_template('success.html')

@app.route('/mysite')
def mysite():
    return render_template('mysite.html')


@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == "POST" and 'username' in request.form and 'password' in request.form:
        # Check username and password
        session['username'] = request.form['username']
        session['password'] = request.form['password']

        username = session['username']
        password = session['password']

        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        if cursor.execute("SELECT * FROM college_enquiry.registration WHERE username=%s AND password=%s", (username, password)):
            data = cursor.fetchone()
            if data:
                session['loggedin'] = True
                session['username'] = data['username']
                msg = 'Logged in Successfully !!'
                return redirect(url_for('index'))
            
                session['username']='admin'
            else:
                msg = "Incorrect username/password !!"
        elif cursor.execute("SELECT * FROM college_enquiry.admin WHERE username=%s AND password=%s", (username, password)):
            return redirect(url_for('admindashboard'))

        else:
            msg = "Incorrect username/password !!"

        # Set session variable to hold the message
        session['msg'] = msg
        return redirect(url_for('login'))  # Redirect back to login page

    # Render the login page with the message
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('username', None)
    session.pop('password', None)
    return redirect(url_for('home'))


@app.route('/home')
def home():
    return render_template('home1.html')

@app.route('/about')
def about():
    return render_template('about.html')
    

@app.route('/profile', methods=["POST","GET"])
def profile():
    username=session['username']
    cursor=mysql.connection.cursor()
    cursor.execute("SELECT * from college_enquiry.registration where username=%s",(username,))
    user=cursor.fetchall()
    print(user[0])
    return render_template('profile.html',data=user[0])


@app.route('/update/<nusername>', methods=['POST'])
def update_profile(nusername):
    if request.method == 'POST':
        #id = request.form['id']
        details=request.form
        email=details['email']
        phone=details['phone']
        address=details['address']
        password=details['password']
        intr_course=details['intr_course']
        pre_degree=details['pre_degree']
        previous_colg=details['previous_colg']
        cet_score=details['cet_score']
        cursor = mysql.connection.cursor()
        query='UPDATE college_enquiry.registration SET email=%s, phone=%s,address=%s,password=%s, intr_course=%s,pre_degree=%s,previous_colg=%s, cet_score=%s where username=%s'
        cursor.execute(query,(email,phone,address,password,intr_course,pre_degree,previous_colg,cet_score,nusername))
        flash('Student Updated Successfully')
        mysql.connection.commit()
        return redirect(url_for('index'))


@app.route('/feedback', methods=['POST', 'GET'])
def feedback():
    if request.method == 'POST' and 'username' in request.form and 'email' in request.form and 'message' in request.form:
        username = request.form['username']
        email = request.form['email']
        message = request.form['message']

        cursor = mysql.connection.cursor()
        query = "INSERT INTO college_enquiry.feedback (username, email, message) VALUES (%s, %s, %s)"
        cursor.execute(query, (username, email, message))
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('index'))

    return render_template('feedback.html')


@app.route('/admindashboard',methods=['POST','GET'])
def admindashboard():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM college_enquiry.registration")
    total_students = cursor.fetchone()[0]
    print(total_students)

    cursor.execute("SELECT COUNT(*) FROM college_enquiry.registration WHERE intr_course = 'mca'")
    mca_students = cursor.fetchone()[0]
    print(mca_students)

    cursor.execute("SELECT COUNT(*) FROM college_enquiry.registration WHERE intr_course = 'mba'")
    mba_students = cursor.fetchone()[0]
    print(mba_students)
    return render_template('admindashboard.html',total=total_students,mca=mca_students ,mba=mba_students)

@app.route('/category')
def category():
    cursor = mysql.connection.cursor()
    query = "SELECT * FROM college_enquiry.chatbot_responses"
    cursor.execute(query)
    data=cursor.fetchall()
    return render_template('category.html',category=data)

@app.route('/add_category', methods =['POST'])
def add_category():
    if request.method=='POST':
        id = request.form['id']
        category = request.form['category']
        answer = request.form['answer']
        cursor = mysql.connection.cursor()
        query='INSERT INTO college_enquiry.chatbot_responses (id,category,answer) VALUES (%s, %s, %s)'
        val=(id, category, answer )
        cursor.execute(query,val)
        mysql.connection.commit()
        flash('Category added successufully')
        return redirect(url_for('category'))
 
@app.route('/edit_category/<id>', methods = ['POST', 'GET'])
def get_category(id):
    cursor = mysql.connection.cursor()
    query='SELECT * FROM college_enquiry.chatbot_responses WHERE id = %s'
    cursor.execute(query,(id,))
    #cursor.execute('SELECT * FROM db.student WHERE id = %s', (id))
    data = cursor.fetchall()
    cursor.close()
    print(data[0])
    print(type(data[0]))
    return render_template('edit_category.html', category = data[0])
 
@app.route('/update_category/<nid>', methods=['POST'])
def update_category(nid):
    if request.method == 'POST':
        #id = request.form['id']
        category = request.form['category']
        answer = request.form['answer']
        cursor = mysql.connection.cursor()
        query='UPDATE college_enquiry.chatbot_responses SET category=%s, answer=%s where id=%s'
        cursor.execute(query,(category,answer,nid))
        flash('Category Updated Successfully')
        mysql.connection.commit()
        return redirect(url_for('category'))

@app.route('/delete_category/<nid>', methods = ['POST','GET'])
def delete_category(nid):
    cursor = mysql.connection.cursor()
    cursor.execute('DELETE FROM college_enquiry.chatbot_responses WHERE id = {0}'.format(nid))
    #query='DELETE FROM db.student WHERE id = %s'
    #cursor.execute(query,(nid))
    mysql.connection.commit()
    flash('Category Removed Successfully')
    return redirect(url_for('category'))


@app.route('/student')
def student():
    cursor = mysql.connection.cursor()
    query = "SELECT * FROM college_enquiry.registration"
    cursor.execute(query)
    data=cursor.fetchall()
    return render_template('student.html',student=data)

 
# @app.route('/edit_student/<userid>', methods = ['POST', 'GET'])
# def get_student(userid):
#     cursor = mysql.connection.cursor()
#     query='SELECT * FROM college_enquiry.registration WHERE userid = %s'
#     cursor.execute(query,(userid,))
#     #cursor.execute('SELECT * FROM db.student WHERE id = %s', (id))
#     data = cursor.fetchall()
#     cursor.close()
#     print(data[0])
#     print(type(data[0]))
#     return render_template('edit_student.html', student = data[0])
 
@app.route('/update_student/<nid>', methods=['POST'])
def update_student(nid):
    if request.method == 'POST':
        #id = request.form['id']
        category = request.form['category']
        answer = request.form['answer']
        cursor = mysql.connection.cursor()
        query='UPDATE college_enquiry.chatbot_responses SET category=%s, answer=%s where id=%s'
        cursor.execute(query,(category,answer,nid))
        flash('Student Updated Successfully')
        mysql.connection.commit()
        return redirect(url_for('student'))

@app.route('/delete_student/<nid>', methods = ['POST','GET'])
def delete_student(nid):
    cursor = mysql.connection.cursor()
    cursor.execute('DELETE FROM college_enquiry.registration WHERE userid = {0}'.format(nid))
    #query='DELETE FROM db.student WHERE id = %s'
    #cursor.execute(query,(nid))
    mysql.connection.commit()
    flash('Student Removed Successfully')
    return redirect(url_for('student'))



@app.route('/display_feedback',methods=['GET','POST'])
def display_feedback():
    cursor = mysql.connection.cursor()
    query = "SELECT * FROM college_enquiry.feedback"
    cursor.execute(query)
    data=cursor.fetchall()
    return render_template('display_feedback.html',feedback=data)

#---------------------------------------------------------------------- Reports Section Start -----------------------------------------------------------------

@app.route('/reports')
def reports():
    return render_template('reports.html')


@app.route('/download/report/pdf')
def download_report1():
    now=datetime.today()
    now2=now.strftime('%Y-%m-%d')
    cursor = mysql.connection.cursor()
    
    cursor.execute("SELECT * FROM college_enquiry.registration")
    result = cursor.fetchall()
    # cursor.execute("SELECT count('sell') from project.register where cust_type='sell'")
    # data=cursor.fetchall()
    # cursor.execute("SELECT count('buy') from project.register where cust_type='buy'")
    # data1=cursor.fetchall()
        
        
    pdf = FPDF()
    pdf.add_page()
        
    page_width = pdf.w - 2 * pdf.l_margin
        
    pdf.set_font('Times','B',21.0) 
    pdf.set_font('Times','U',21.0) 
    pdf.image('static/images/kit_logo.png', x = (pdf.w -120) / 2 , y = 10, w =120, h =40, type = '', link = '')
    # pdf.cell(page_width, 0.0, "GOVARDHAN DUDH DAIRY", align='C')
    pdf.set_font('Times','B',16.0)
    pdf.ln(50)
    pdf.set_font('Times','B',18.0) 
    pdf.cell(page_width, 0.0, "Details Of All Student", align='C')
    pdf.ln(10)
    pdf.set_font('Times','B',12.0) 
    pdf.cell(page_width, 0.0, 'Date :- '+str(now2), align='L')
    pdf.ln(5)
    pdf.set_font('Times','',10.0) 
    # pdf.cell(page_width, 0.0, 'Total Suppliers :- '+str(data[0][0]), align='L')
    # pdf.ln(5)
    # pdf.cell(page_width, 0.0, 'Total Customers :- '+str(data1[0][0]), align='L')

    

    pdf.ln(10)


    pdf.set_font('Times', 'B', 12)
        
    col_width = page_width/6
        
    th = 5
    i=1
    pdf.cell(col_width,5,"Sr.No",border=1,align='C')
    pdf.cell(col_width,5,"Name",border=1,align='C')
    # pdf.cell(col_width,5,"Email",border=1)
    pdf.cell(col_width,5,"Phone",border=1)
    pdf.cell(col_width,5,"Interested Course",border=1,align='C')
    pdf.cell(col_width,5,"Previous degree",border=1,align='C')
    # pdf.cell(col_width,5,"previous college",border=1,align='C')
    pdf.cell(col_width,5,"CET SCORE",border=1,align='C')

    pdf.ln(5)
    pdf.set_font('Times', '', 10)
    for col in result:
        pdf.cell(col_width, th, str(i), border=1,align='C')
        pdf.cell(col_width, th, (col[0]), border=1)
        # pdf.cell(col_width, th, (col[1]), border=1)
        pdf.cell(col_width, th, str(col[2]), border=1)
        pdf.cell(col_width, th, str(col[6]), border=1,align='C')
        pdf.cell(col_width, th, (col[7]), border=1,align='C')
        # pdf.cell(col_width, th, (col[8]), border=1,align='C')
        pdf.cell(col_width, th, str(col[9]), border=1,align='C')
        i=i+1
        pdf.ln(th)
        
    pdf.ln(5)
         
    pdf.set_font('Times','',10.0) 
    pdf.cell(page_width, 0.0, '- end of report -', align='C')
    cursor.close()
            
    return Response(pdf.output(dest='S').encode('latin-1'), mimetype='application/pdf', headers={'Content-Disposition':'attachment;filename=All_Students.pdf'})


@app.route('/mca_download/report/pdf')
def download_report2():
    now=datetime.today()
    now2=now.strftime('%Y-%m-%d')
    cursor = mysql.connection.cursor()
    
    cursor.execute("SELECT * FROM college_enquiry.registration WHERE intr_course = 'mca'")
    result = cursor.fetchall()
    # cursor.execute("SELECT count('sell') from project.register where cust_type='sell'")
    # data=cursor.fetchall()
    # cursor.execute("SELECT count('buy') from project.register where cust_type='buy'")
    # data1=cursor.fetchall()
        
        
    pdf = FPDF()
    pdf.add_page()
        
    page_width = pdf.w - 2 * pdf.l_margin
        
    pdf.set_font('Times','B',21.0) 
    pdf.set_font('Times','U',21.0) 
    pdf.image('static/images/kit_logo.png', x = (pdf.w -120) / 2 , y = 10, w =120, h =40, type = '', link = '')
    # pdf.cell(page_width, 0.0, "GOVARDHAN DUDH DAIRY", align='C')
    pdf.set_font('Times','B',16.0)
    pdf.ln(50)
    pdf.set_font('Times','B',18.0) 
    pdf.cell(page_width, 0.0, "Details Of MCA Student", align='C')
    pdf.ln(10)
    pdf.set_font('Times','B',12.0) 
    pdf.cell(page_width, 0.0, 'Date :- '+str(now2), align='L')
    pdf.ln(5)

    pdf.set_font('Times','',10.0) 
    # pdf.cell(page_width, 0.0, 'Total Suppliers :- '+str(data[0][0]), align='L')
    # pdf.ln(5)
    # pdf.cell(page_width, 0.0, 'Total Customers :- '+str(data1[0][0]), align='L')

    

    pdf.ln(10)


    pdf.set_font('Times', 'B', 12)
        
    col_width = page_width/6
        
    th = 5
    i=1
    pdf.cell(10,5,"Sr.No",border=1,align='C')
    pdf.cell(col_width,5,"Name",border=1,align='C')
    pdf.cell(45,5,"Email",border=1)
    pdf.cell(col_width,5,"Phone",border=1)
    # pdf.cell(col_width,5,"Interested Course",border=1,align='C')
    pdf.cell(col_width,5,"previous degree",border=1,align='C')
    # pdf.cell(col_width,5,"previous college",border=1,align='C')
    pdf.cell(col_width,5,"CET SCORE",border=1,align='C')

    pdf.ln(5)
    pdf.set_font('Times', '', 10)
    for col in result:
        pdf.cell(10, 5, str(i), border=1,align='C')
        pdf.cell(col_width, th, (col[0]), border=1)
        pdf.cell(45, th, (col[1]), border=1)
        pdf.cell(col_width, th, str(col[2]), border=1)
        pdf.cell(col_width, th, str(col[7]), border=1,align='C')
        # pdf.cell(col_width, th, (col[7]), border=1,align='C')
        # pdf.cell(col_width, th, (col[8]), border=1,align='C')
        pdf.cell(col_width, th, str(col[9]), border=1,align='C')
        i=i+1
        pdf.ln(th)
        
    pdf.ln(5)
         
    pdf.set_font('Times','',10.0) 
    pdf.cell(page_width, 0.0, '- end of report -', align='C')
    cursor.close()
            
    return Response(pdf.output(dest='S').encode('latin-1'), mimetype='application/pdf', headers={'Content-Disposition':'attachment;filename=All_MCA_student.pdf'})



@app.route('/mba_download/report/pdf')
def download_report3():
    now=datetime.today()
    now2=now.strftime('%Y-%m-%d')
    cursor = mysql.connection.cursor()
    
    cursor.execute("SELECT * FROM college_enquiry.registration WHERE intr_course = 'mba'")
    result = cursor.fetchall()
    # cursor.execute("SELECT count('sell') from project.register where cust_type='sell'")
    # data=cursor.fetchall()
    # cursor.execute("SELECT count('buy') from project.register where cust_type='buy'")
    # data1=cursor.fetchall()
        
        
    pdf = FPDF()
    pdf.add_page()
        
    page_width = pdf.w - 2 * pdf.l_margin
        
    pdf.set_font('Times','B',21.0) 
    pdf.set_font('Times','U',21.0) 
    pdf.image('static/images/kit_logo.png', x = (pdf.w -120) / 2 , y = 10, w =120, h =40, type = '', link = '')
    # pdf.cell(page_width, 0.0, "GOVARDHAN DUDH DAIRY", align='C')
    pdf.set_font('Times','B',16.0)
    pdf.ln(50)
    pdf.set_font('Times','B',18.0) 
    pdf.cell(page_width, 0.0, "Details Of MBA Student", align='C')
    pdf.ln(10)
    pdf.set_font('Times','B',12.0) 
    pdf.cell(page_width, 0.0, 'Date :- '+str(now2), align='L')
    pdf.ln(5)
    pdf.set_font('Times','',10.0) 
    # pdf.cell(page_width, 0.0, 'Total Suppliers :- '+str(data[0][0]), align='L')
    # pdf.ln(5)
    # pdf.cell(page_width, 0.0, 'Total Customers :- '+str(data1[0][0]), align='L')

    

    pdf.ln(10)


    pdf.set_font('Times', 'B', 12)
        
    col_width = page_width/6
        
    th = 5
    i=1
    pdf.cell(10,5,"Sr.No",border=1,align='C')
    pdf.cell(col_width,5,"Name",border=1,align='C')
    pdf.cell(45,5,"Email",border=1)
    pdf.cell(col_width,5,"Phone",border=1)
    # pdf.cell(col_width,5,"Interested Course",border=1,align='C')
    pdf.cell(col_width,5,"previous degree",border=1,align='C')
    # pdf.cell(col_width,5,"previous college",border=1,align='C')
    pdf.cell(col_width,5,"CET SCORE",border=1,align='C')

    pdf.ln(5)
    pdf.set_font('Times', '', 10)
    for col in result:
        pdf.cell(10, 5, str(i), border=1,align='C')
        pdf.cell(col_width, th, (col[0]), border=1)
        pdf.cell(45, th, (col[1]), border=1)
        pdf.cell(col_width, th, str(col[2]), border=1)
        pdf.cell(col_width, th, str(col[7]), border=1,align='C')
        # pdf.cell(col_width, th, (col[7]), border=1,align='C')
        # pdf.cell(col_width, th, (col[8]), border=1,align='C')
        pdf.cell(col_width, th, str(col[9]), border=1,align='C')
        i=i+1
        pdf.ln(th)
        
    pdf.ln(5)
         
    pdf.set_font('Times','',10.0) 
    pdf.cell(page_width, 0.0, '- end of report -', align='C')
    cursor.close()
            
    return Response(pdf.output(dest='S').encode('latin-1'), mimetype='application/pdf', headers={'Content-Disposition':'attachment;filename=All_MBA_student.pdf'})


@app.route('/feedback/report/pdf')
def download_report4():
    now=datetime.today()
    now2=now.strftime('%Y-%m-%d')
    cursor = mysql.connection.cursor()
    
    cursor.execute("SELECT * FROM college_enquiry.feedback")
    result = cursor.fetchall()
    # cursor.execute("SELECT count('sell') from project.register where cust_type='sell'")
    # data=cursor.fetchall()
    # cursor.execute("SELECT count('buy') from project.register where cust_type='buy'")
    # data1=cursor.fetchall()
        
        
    pdf = FPDF()
    pdf.add_page()
        
    page_width = pdf.w - 2 * pdf.l_margin
        
    pdf.set_font('Times','B',21.0) 
    pdf.set_font('Times','U',21.0) 
    pdf.image('static/images/kit_logo.png', x = (pdf.w -120) / 2 , y = 10, w =120, h =40, type = '', link = '')
    # pdf.cell(page_width, 0.0, "GOVARDHAN DUDH DAIRY", align='C')
    pdf.set_font('Times','B',16.0)
    pdf.ln(50)
    pdf.set_font('Times','B',18.0) 
    pdf.cell(page_width, 0.0, "Detail Of Student Feeback", align='C')
    pdf.ln(10)
    pdf.set_font('Times','B',12.0) 
    pdf.cell(page_width, 0.0, 'Date :- '+str(now2), align='L')
    pdf.ln(5)
    pdf.set_font('Times','',10.0) 
    # pdf.cell(page_width, 0.0, 'Total Suppliers :- '+str(data[0][0]), align='L')
    # pdf.ln(5)
    # pdf.cell(page_width, 0.0, 'Total Customers :- '+str(data1[0][0]), align='L')

    

    pdf.ln(10)


    pdf.set_font('Times', 'B', 12)
        
    col_width = page_width/3
        
    th = 5
    i=1
    pdf.cell(col_width,5,"Sr.No",border=1,align='C')
    pdf.cell(col_width,5,"Name",border=1,align='C')
    # pdf.cell(col_width,5,"Email",border=1)
    pdf.cell(col_width,5,"Feedback",border=1)
    

    pdf.ln(5)
    pdf.set_font('Times', '', 10)
    for col in result:
        pdf.cell(col_width, th, str(i), border=1,align='C')
        pdf.cell(col_width, th, (col[0]), border=1)
        pdf.cell(col_width, th, str(col[2]), border=1)
        
        i=i+1
        pdf.ln(th)
        
    pdf.ln(5)
         
    pdf.set_font('Times','',10.0) 
    pdf.cell(page_width, 0.0, '- end of report -', align='C')
    cursor.close()
            
    return Response(pdf.output(dest='S').encode('latin-1'), mimetype='application/pdf', headers={'Content-Disposition':'attachment;filename=feedback.pdf'})


if __name__ == '__main__':
    app.run(debug=True)