
from os import system
from random import randint
from time import sleep

student_profile = [
    [70946,"Rowan","Frank",54,"female","958893","362586","09121474744","B","A",51,16,48,"augue"],
    [27348,"Eaton","Decker",34,"male","842952","658689","09124137841","B","D",23,10,11,"ad litora torquent per conubia "],
    [12222,"Marsden","Giles",40,"female","493804","751217","09121252512","B","A",23,76,33,"pellentesque, tellus sem mollis dui"],
    [89786,"May","Spenc",73,"femal","86766","52299","0912983981","B","D",8,84,42,"orci em eget massa. Suspendisse eleifend. Cras sed leo."],
    [28661,"Kellie","Bush",87,"female","255690","673165","09128309461","E","D",83,88,48,"libero lacus, varius et, euismod et, commodo at, libero. Morbi accumsan laoreet ipsum."],
    [94461,"Julie","Harmon",36,"female","339664","999424","09121125487","B","A",57,26,46,"id, ante."],
    [17204,"Rachel","Booker",24,"female","270719","129493","09124268973","C","D",64,63,69,"ultrices a, auctor non, feugiat nec, diam. Duis mi enim, condimentum eget,"],
    [13761,"Todd","Tanner",22,"female","295514","455644","09124395812","B","D",96,61,88,"enim non"],
    [30834,"Jesse","Waters",28,"other","425363","431505","09121906288","E","D",59,87,29,"risus. Nulla eget metus eu erat semper rutrum. Fusce dolor quam, elementum at, egestas a,"],
    [17320,"Holmes","Britt",37,"male","286032","706598","09120192662","B","A",43,96,98,"mus. Aenean eget magna. Suspendisse tristique"],
]

user_select = True

while user_select :
    #region get menu
    print("\n 1. [A]dd student")
    print(" 2. [D]isplay student")
    print(" 3. [R]emove student")
    print(" 4. [E]dit student")
    print(" 5. [S]earch contact")
    print(" 6. [B]est")
    print(" 7. [Q]uit")
    menu = input("Menu : ")
    system("cls")
    #endregion

    if menu in ["1", "A"]:
        add_student = True

        while add_student :
            
            if input("Do you want to add a student (yes - etc ) : ") == "yes":
                system("cls")

                # region code
                flag = True

                while flag:
                    code = randint(10000, 99999)
                    
                    unique_code = None

                    for student in student_profile:
                        if student[0] == code:
                            unique_code = student

                    if unique_code == None:
                            flag = False
                # endregion

                # region name
                flag = True

                while flag:
                    name = input("Name : ")
                    system("cls")

                    if name != "":
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region family
                flag = True

                while flag:
                    family = input("Family : ")
                    system("cls")

                    if family != "":
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region age
                flag = True

                while flag:
                    age = int(input("Age : "))
                    system("cls")

                    if 17 < age < 121:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region gender
                flag = True

                while flag:
                    gender = input("Gender : ")
                    system("cls")

                    if gender in ["male", "female", "other"]:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region national code
                flag = True

                while flag:
                    nationalcode = input("National Code : ")
                    system("cls")

                    if nationalcode == "":
                        print("Error!!!, ", end="")
                    else:
                        find_student = None

                        for student in student_profile:
                            if student[5] == nationalcode:
                                find_student = student

                        if find_student == None:
                            flag = False
                        else:
                            print("Error!!!!,", nationalcode, "Exits")
                # endregion

                # region student code
                flag = True

                while flag:
                    studentcode = input("Student Code : ")
                    system("cls")

                    if studentcode == "":
                        print("Error!!!, ", end="")
                    else:
                        find_student = None

                        for student in student_profile:
                            if student[6] == studentcode:
                                find_student = student

                        if find_student == None:
                            flag = False
                        else:
                            print("Error!!!!,", studentcode, "Exits")
                # endregion

                # region phone
                flag = True

                while flag:
                    phone = input("Phone : ")
                    system("cls")

                    if phone == "":
                        print("Error!!!, ", end="")
                    else:
                        find_student = None

                        for student in student_profile:
                            if student[7] == phone:
                                find_student = student

                        if find_student == None:
                            flag = False
                        else:
                            print("Error!!!!,", phone, "Exits")

                # endregion

                # region class
                flag = True

                while flag:
                    class_ = input("Class Name : ")
                    system("cls")

                    if class_ in ["E", "B", "C"]:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region status
                flag = True

                while flag:
                    status = input("Select Status : [A]ctive or [D]eactive  ? ")
                    system("cls")

                    if status in ["A", "D"]:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region PHP score
                flag = True

                while flag:
                    php = float(input("PHP score : "))
                    system("cls")

                    if 0 <= php <= 100:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region python score
                flag = True

                while flag:
                    python = float(input("Python Score : "))
                    system("cls")

                    if 0 <= python <= 100:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region Java score
                flag = True

                while flag:
                    java = float(input("Java Score : "))
                    system("cls")

                    if 0 <= java <= 100:
                        flag = False
                    else:
                        print("Error!!!, ", end="")
                # endregion

                # region description
                description = input("Description : ")
                system("cls")
                # endregion

                student = [code,name,family,age,gender,nationalcode,studentcode,phone,class_,status,php,python,java,description]
                student_profile.append(student)
            else:
                system("cls")
                add_student = False

    elif menu in ["2", "D"]:
        
        if input("Do you want to display all columns (yes-etc) : ") == "yes":
            system("cls")
            display_column = ["code","name","family","age","gender","nationalcode","studentcode","phone","class_","status","php","python","java","description"]
            display_index = [0,1,2,3,4,5,6,7,8,9,10,11,12,13]
        else:
            system("cls")

            #region get display colums
            flag = True
            display_column = []
            display_index = []

            while flag:
                print("Display columns : ", *display_column)
                column = input("\nDisplay column 1.[C]ode 2.[N]ame 3.[F]amily 4.[A]ge 5.[G]ender 6.[N]ationalcode 7.[S]tudentcode 8.[P]hone 9.[C]lassname 10.[S]tatuse 11.[P]hp 12.[P]ython 13.[J]ava 14.[D]esc 15.[E]xit : ")
                system("cls")

                if column in ["15", "E"]:
                    flag = False

                if column in ["2", "N"] and ("name" not in display_column):
                    display_column.append("name")
                    display_index.append(1)

                elif column in ["3", "F"] and ("family" not in display_column):
                    display_column.append("family")
                    display_index.append(2)

                elif column in ["4", "A"] and ("age" not in display_column):
                    display_column.append("age")
                    display_index.append(3)    

                elif column in ["5", "G"] and ("gender" not in display_column):
                    display_column.append("gender")
                    display_index.append(4)

                elif column in ["6", "N"] and ("nationalcode" not in display_column):
                    display_column.append("nationalcode")
                    display_index.append(5)    

                elif column in ["7", "S"] and ("studentcode" not in display_column):
                    display_column.append("studentcode")
                    display_index.append(6)

                elif column in ["8", "P"] and ("phone" not in display_column):
                    display_column.append("phone")
                    display_index.append(7)    

                elif column in ["9", "C"] and ("class_" not in display_column):
                    display_column.append("class_")
                    display_index.append(8)

                elif column in ["10", "S"] and ("status" not in display_column):
                    display_column.append("status")
                    display_index.append(9)    

                elif column in ["11", "P"] and ("php" not in display_column):
                    display_column.append("php")
                    display_index.append(10)

                elif column in ["12", "P"] and ("python" not in display_column):
                    display_column.append("phyton")
                    display_index.append(11)  

                elif column in ["13", "J"] and ("java" not in display_column):
                    display_column.append("java")
                    display_index.append(12)

                elif column in ["14", "D"] and ("desc" not in display_column):
                    display_column.append("desc")
                    display_index.append(13)    

                else:
                    print("Error!!!")
            # endregion

        # region display student
        print("************************************************************************************")
        row_num = 1

        for student in student_profile:
            print(row_num, end="\t")
            code, name, family, age, gender, nationalcode, studentcode, phone, class_, status, php, python, java, description = student

            print("Code : ", code, "- FullName : ", name," ", family, "- (", gender, "-", status, ")-(", phone, ")" )
            print("age : ", age, "- National Code : ", nationalcode)
            print("Student Code : ", studentcode, "- Class : ", class_)
            print("Score => PHP : ", php, ", Python : ", python, ", Java : ", java)
            print("Description : ", description, end="\n\n")

            row_num += 1
        print("************************************************************************************")
        sleep(2)
        # endregion
            
    elif menu in ["3", "R"]:
        remove_continue = True

        while remove_continue:
            if input("\n\nDo you want to remove a student profile ? (yes - etc) ") !="yes":
                system("cls")
                remove_continue = False

            else:
                system("cls")

                # region show search result
                print("-------------------------------------------------------------------------")
                row_num = 1

                for student in student_profile:
                    code, name, family, age, gender, nationalcode, studentcode, phone, class_, status, php, python, java, description = student
                    
                    print("Code : ", code, "- FullName : ", name," ", family, "- (", gender, "-", status, ")-(", phone, ")" )
                    print("age : ", age, "- National Code : ", nationalcode)
                    print("Student Code : ", studentcode, "- Class : ", class_)
                    print("Score => PHP : ", php, ", Python : ", python, ", Java : ", java)
                    print("Description : ", description, end="\n\n")
                    row_num += 1

                if not student_profile:
                    print("No student profiles found!")

                print("-------------------------------------------------------------------------")
                sleep(2)
                # endregion

                if student_profile:
            
                    # region specify the title to be deleted
                    del_title = input("Based on what title do you want to delete ? \n( 1.Code 2.National Code 3.Student code 4.Phone ) ")
                        
                    if del_title == "1":
                        #region handle removal by code
                        code = input("Enter the code: ")
                        system("cls")
                        find_student = None

                        for student in student_profile :
                            if student[0] == int(code):
                                find_student = student

                        if find_student is None:
                            print("Error!!!!" , code, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")   
                            
                            if input("\nAre you sure remove this contact (yes-etc) : ") == "yes":
                                student_profile.remove(find_student)
                                system("cls")
                                print("Done")
                            else:
                                system("cls") 
                        # endregion

                    elif del_title == "2":
                        #region handle removal by national code
                        nationalcode = input("Enter the national code: ")
                        system("cls")
                        find_student = None

                        for student in student_profile:
                            if student[5] == nationalcode:
                                find_student = student
                                

                        if find_student is None:
                            print("Error!!!!", nationalcode, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")

                            # This should be edit functionality, not remove
                            # TODO: Implement edit functionality for this search method
                            print("Edit functionality for this search method not implemented yet.")
                            system("cls")

                        # endregion 
                    elif del_title == "3":
                        #  region handle removal by student code
                        studentcode = input("Enter the student code: ")
                        system("cls")
                        find_student = None

                        for student in student_profile:
                            if student[6] == studentcode:
                                find_student = student
                                

                        if find_student is None:
                            print("Error!!!!", studentcode, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")

                            # This should be edit functionality, not remove
                            # TODO: Implement edit functionality for this search method
                            print("Edit functionality for this search method not implemented yet.")
                            system("cls")

                    # endregion

                    elif del_title == "4":
                        #  region handle removal by phone number
                        phone = input("Enter the phone number: ")
                        system("cls")
                        find_student = None

                        for student in student_profile:
                            if student[7] == phone:
                                find_student = student
                                
                        if find_student is None:
                            print("Error!!!!", phone, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")

                            # This should be edit functionality, not remove
                            # TODO: Implement edit functionality for this search method
                            print("Edit functionality for this search method not implemented yet.")
                            system("cls")

                        # endregion 
                    else:
                        print("Invalid choice! Please enter a valid option.")

                    # endregion

    elif menu in ["4", "E"]:
        edit_continue = True

        while edit_continue:
            if input("\n\nDo you want to edit a student profile ? (yes - etc) ") !="yes":
                system("cls")
                edit_continue = False

            else:
                system("cls")

                # region show search result
                print("-------------------------------------------------------------------------")
                row_num = 1

                for student in student_profile:
                    code, name, family, age, gender, nationalcode, studentcode, phone, class_, status, php, python, java, description = student
                    
                    print("Code : ", code, "- FullName : ", name," ", family, "- (", gender, "-", status, ")-(", phone, ")" )
                    print("age : ", age, "- National Code : ", nationalcode)
                    print("Student Code : ", studentcode, "- Class : ", class_)
                    print("Score => PHP : ", php, ", Python : ", python, ", Java : ", java)
                    print("Description : ", description, end="\n\n")
                    row_num += 1

                if not student_profile:
                    print("No student profiles found!")

                print("-------------------------------------------------------------------------")
                sleep(2)
                # endregion

                if student_profile:
            
                    # region specify the title to be edit
                    del_title = input("Based on what title do you want to edit ? \n( 1.Code 2.National Code 3.Student code 4.Phone ) ")
                        
                    if del_title == "1":
                        #region handle edition by code
                        code = input("Enter the code: ")
                        system("cls")
                        find_student = None

                        for student in student_profile :
                            if student[0] == int(code):
                                find_student = student

                        if find_student is None:
                            print("Error!!!!" , code, "does not exist!")
                        else:
                                #region get display colums
                                edit_student = True
                                
                                while edit_student:

                                    print("Found student : ")
                                    print("-------------------------------------------------------------------------")
                                    print("Code : ", find_student[0])
                                    print("Fullname : ", find_student[1], find_student[2])
                                    print("Age : ", find_student[3])
                                    print("Gender : ", find_student[4])
                                    print("National Code :", find_student[5])
                                    print("Student Code : ", find_student[6])
                                    print("Phone : ", find_student[7])
                                    print("Class name : ", find_student[8])
                                    if find_student[9] == "A":
                                        print("Status : Active")
                                    else:
                                        print("Status : Deactive")
                                    print("PHP Score : ", find_student[10])
                                    print("Python Score : ", find_student[11])
                                    print("Java Score : ", find_student[12])
                                    print("Description : ", find_student[13])
                                    print("-------------------------------------------------------------------------")
                                    edit_column = input("\nEdit column 1.[C]ode 2.[N]ame 3.[F]amily 4.[A]ge 5.[G]ender 6.[N]ationalcode 7.[S]tudentcode 8.[P]hone 9.[C]lassname 10.[S]tatuse 11.[P]hp 12.[P]ython 13.[J]ava 14.[D]esc 15.[E]xit : ")
                                    system("cls")

                                    if edit_column in ["15", "E"]:
                                        edit_student = False

                                    elif edit_column in ["2", "N"] :
                                        # region new name
                                        flag = True

                                        while flag:
                                            new_name = input("New Name : ")
                                            system("cls")

                                            if new_name != "":
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[1] = new_name
                                        
                                    elif edit_column in ["3", "F"]:
                                        # region new family
                                        flag = True

                                        while flag:
                                            new_family = input("New family : ")
                                            system("cls")

                                            if new_family != "":
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[2] = new_family

                                    elif edit_column in ["4", "A"]:
                                        # region new age
                                        flag = True

                                        while flag:
                                            new_age = int(input("new Age : "))
                                            system("cls")

                                            if 17 < new_age < 121:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[3]=new_age

                                    elif edit_column in ["5", "G"]:
                                        # region new gender
                                        flag = True

                                        while flag:
                                            new_gender = input("New Gender : ")
                                            system("cls")

                                            if new_gender in ["male", "female", "other"]:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[4]=new_gender

                                    elif edit_column in ["6", "N"] :
                                        # region new national code
                                        flag = True

                                        while flag:
                                            new_nationalcode = input("new National Code : ")
                                            system("cls")

                                            if new_nationalcode == "":
                                                print("Error!!!, ", end="")

                                            elif new_nationalcode == find_student[5]:
                                                flag = False

                                            else:
                                                find_std = None

                                                for std in student_profile:
                                                    if std[5] == new_nationalcode:
                                                        find_std = std

                                                if find_std == None:
                                                    flag = False
                                                else:
                                                    print("Error!!!!,", new_nationalcode, "Exits")
                                        # endregion 
                                        find_student[5]=new_nationalcode

                                    elif edit_column in ["7", "S"]:
                                        #region new student code
                                        flag = True

                                        while flag:
                                            new_studentcode = input("new Student Code : ")
                                            system("cls")

                                            if new_studentcode == "":
                                                print("Error!!!, ", end="")

                                            elif new_studentcode == find_student[6]:
                                                flag = False

                                            else:
                                                find_std = None

                                                for std in student_profile:
                                                    if std[6] == new_studentcode:
                                                        find_std = std

                                                if find_std == None:
                                                    flag = False
                                                else:
                                                    print("Error!!!!,", new_studentcode, "Exits")
                                        # endregion
                                        find_student[6]=new_studentcode

                                    elif edit_column in ["8", "P"] :
                                        # region new phone
                                        flag = True

                                        while flag:
                                            new_phone = input("new Phone : ")
                                            system("cls")

                                            if new_phone == "":
                                                print("Error!!!, ", end="")

                                            elif new_phone == find_student[7]:
                                                flag = False

                                            else:
                                                find_std = None

                                                for std in student_profile:
                                                    if std[7] == new_phone:
                                                        find_std = std

                                                if find_std == None:
                                                    flag = False
                                                else:
                                                    print("Error!!!!,", new_phone, "Exits")

                                        # endregion
                                        find_student[7]=new_phone

                                    elif edit_column in ["9", "C"] :
                                       # region  new new_class
                                        flag = True 
                                        while flag:
                                            new_class_ = input("new Class Name : ")
                                            system("cls")   
                                            if new_class_ in ["E", "B", "C"]:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[8]=new_class_

                                    elif edit_column in ["10", "S"] :
                                        # region new status
                                        flag = True

                                        while flag:
                                            new_status = input("Select new Status : [A]ctive or [D]eactive  ? ")
                                            system("cls")

                                            if new_status in ["A", "D"]:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[9]=new_status

                                    elif edit_column in ["11", "P"]:
                                        # region new PHP score
                                        flag = True

                                        while flag:
                                            new_php = float(input("new PHP score : "))
                                            system("cls")

                                            if 0 <= new_php <= 100:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[10]=new_php
                                    
                                    elif edit_column in ["12", "P"]:
                                        # region new Python score
                                        flag = True

                                        while flag:
                                            new_python = float(input("new Python score : "))
                                            system("cls")

                                            if 0 <= new_python <= 100:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[11]=new_python

                                    elif edit_column in ["13", "J"]:
                                        # region new java score
                                        flag = True

                                        while flag:
                                            new_java = float(input("new java score : "))
                                            system("cls")

                                            if 0 <= new_java <= 100:
                                                flag = False
                                            else:
                                                print("Error!!!, ", end="")
                                        # endregion
                                        find_student[12]=new_java

                                    elif edit_column in ["14", "D"]:
                                        # region new description
                                        new_description = input("new Description : ")
                                        system("cls")
                                        # endregion
                                        find_student[13]= new_description

                                    else:
                                        print("Error!!!")
                                # endregion                            
                        # endregion
                                 
                    elif del_title == "2":
                        #region handle edition by national code
                        nationalcode = input("Enter the national code: ")
                        system("cls")
                        find_student = None

                        for student in student_profile:
                            if student[5] == nationalcode:
                                find_student = student
                                

                        if find_student is None:
                            print("Error!!!!", nationalcode, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")

                            # This should be edit functionality, not remove
                            # TODO: Implement edit functionality for this search method
                            print("Edit functionality for this search method not implemented yet.")
                            system("cls")
                        # endregion 

                    elif del_title == "3":
                        #  region handle edition by student code
                        studentcode = input("Enter the student code: ")
                        system("cls")
                        find_student = None

                        for student in student_profile:
                            if student[6] == studentcode:
                                find_student = student
                                

                        if find_student is None:
                            print("Error!!!!", studentcode, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")

                            # This should be edit functionality, not remove
                            # TODO: Implement edit functionality for this search method
                            print("Edit functionality for this search method not implemented yet.")
                            system("cls")

                        # endregion

                    elif del_title == "4":
                        #  region handle edition by phone number
                        phone = input("Enter the phone number: ")
                        system("cls")
                        find_student = None

                        for student in student_profile:
                            if student[7] == phone:
                                find_student = student

                        if find_student is None:
                            print("Error!!!!", phone, "does not exist!")
                        else:
                            print("Found student : ")
                            print("-------------------------------------------------------------------------")
                            print("Code : ", find_student[0])
                            print("Fullname : ", find_student[1], find_student[2])
                            print("Age : ", find_student[3])
                            print("Gender : ", find_student[4])
                            print("National Code :", find_student[5])
                            print("Student Code : ", find_student[6])
                            print("Phone : ", find_student[7])
                            print("Class name : ", find_student[8])
                            if find_student[9] == "A":
                                print("Status : Active")
                            else:
                                print("Status : Deactive")
                            print("PHP Score : ", find_student[10])
                            print("Python Score : ", find_student[11])
                            print("Java Score : ", find_student[12])
                            print("Description : ", find_student[13])
                            print("-------------------------------------------------------------------------")

                            # This should be edit functionality, not remove
                            # TODO: Implement edit functionality for this search method
                            print("Edit functionality for this search method not implemented yet.")
                            system("cls")
                        # endregion 
                    else:
                        print("Invalid choice! Please enter a valid option.")

                    # endregion

    elif menu in ["5", "S"]:
        search_continue = True

        while search_continue:

            if input("\n\nDo you want to search among student profiles? ? (yes - etc) ") !="yes":
                system("cls")
                search_continue = False

            else:
                system("cls")
        
                search_val = input("what are you looking for? ")
                system("cls")
                
                # region show search result
                print("-------------------------------------------------------------------------")
                row_num = 1
                check_found = False

                for student in student_profile:
                    if search_val in student:
                        check_found = True
                        code, name, family, age, gender, nationalcode, studentcode, phone, class_, status, php, python, java, description = student
                     
                        print(row_num)
                        print("code : ", code, "- FullName : ", name," ", family, "- (", gender, "-", status, ")-(", phone, ")" )
                        print("age : ", age, "- National Code : ", nationalcode)
                        print("Student Code : ", studentcode, "- Class : ", class_)
                        print("Score => PHP : ", php, ", Python : ", python, ", Java : ", java)
                        print("Description : ", description, end="\n\n")
                        row_num += 1

                if not check_found:
                    print("not found!!!!", search_val)

                print("-------------------------------------------------------------------------")
                sleep(2)
                # endregion

    elif menu in ["6", "B"]:
        score_choice = True

        # region select the lesson she wants to see the best score of
        while score_choice:
            best_score = input("First student, which lesson do you want to know \n (1.PHP 2.Python 3.Java )? ")

            if best_score == "1":
                subject = "php"
                score_choice = False

            elif best_score == "2":
                subject = "python"
                score_choice = False

            elif best_score == "3":
                subject = "java"
                score_choice = False

            else:
                print("error!!! try again ")
        # endregion
        
        # region find the best score in the selected course
        best_grade = -1
        best_student_name = None
        
        for student in student_profile:
            code, name, family, age, gender, nationalcode, studentcode, phone, class_, status, php, python, java, description = student
            
            if subject == "php" and php > best_grade:
                best_grade = php
                best_student_name = f"{name} {family}"
            elif subject == "python" and python > best_grade:
                best_grade = python
                best_student_name = f"{name} {family}"
            elif subject == "java" and java > best_grade:
                best_grade = java
                best_student_name = f"{name} {family}"

        if best_student_name:
            print(f"Best score in {subject}: {best_grade} by {best_student_name}")
        else:
            print(f"No students found for {subject}")
        # endregion 

        # region Find the best average score
        highest_average = -1
        best_student_name = None
        
        for student in student_profile:
            code, name, family, age, gender, nationalcode, studentcode, phone, class_, status, php, python, java, description = student
            
            average = (php + python + java) / 3
            if average > highest_average:
                highest_average = average
                best_student_name = f"{name} {family}"

        if best_student_name:
            print(f"Top Average: {highest_average:.2f} by {best_student_name}")
        else:
            print("No students found")
        # endregion

    elif menu in ["7", "Q"]:
        user_select = False

    else :
        print("Erorr!!!")


