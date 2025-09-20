from pyscript import document, display

def generate_msg(e):
    
    name = str(document.getElementById("name").value)
    age = str(document.getElementById("age").value)
    school = str(document.getElementById("school").value)
    notes = '''name is a age year old student at school.
    \nThis information was retrieved via input fields and displayed \nusing a 
    multiline string in Python via PyScript
    '''
    notes = notes.replace("name", name).replace("age", age).replace("school", school) 
    #line 12 is used to replace the name, age, and school portions of text into their respective variables

    display(f"Name: {name}", target="name1") #displays name
    display(f"Age: {age}", target="age1") #displays age
    display(f"School: {school}", target="school1") #displays school
    display(notes, target="notes") #displays notes with replaced text

    #the f syntax was previously discussed during our first practices. 
    #its used to put strings alongside variables

