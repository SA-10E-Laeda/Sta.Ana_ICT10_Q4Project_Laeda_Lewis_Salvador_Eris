from pyscript import document
#shows alerts
from pyscript import window


class Classmate:
    def __init__(self, name, section, favorite_subject, class_number, quote):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject
        self.class_number = class_number
        self.quote = quote

    def present(self):
        return f"<div class='card p-3' style='background-color: #ece6c7;'><div class='card-body'><h5 class='card-title'>{self.name}</h5><h6 class='card-subtitle mb-2' style='text-indent:30px;'><b>   - {self.section}</b></h6><p class='card-text'>Favorite Subject: {self.favorite_subject}</p><p class='card-text'>Class Number: {self.class_number}</p><p class='card-text' style='font-style: italic;'>\"{self.quote}\"</p></div></div>"

#6 random classmates
classmates = [
    Classmate("Julian Casablancas", "ICT 10-S", "Music", 1, "Desire is individual. Happiness is common."),
    Classmate("Maryam Mirzakhani", "ICT 10-R", "Mathematics", 2, "I like crossing the imaginary boundaries people set up between different fields."),
    Classmate("Vladimir Nabokov", "ICT 10-S", "English", 3, "And the rest is rust and stardust."),
    Classmate("Cecilia Payne", "ICT 10-R", "Science", 4, "Your reward will be the widening of the horizon as you climb. And if you achieve that reward, you will ask no other."),
    Classmate("E.M. Rose", "ICT 10-E", "History", 5, "Everyone needs someone who believes in them."),
    Classmate("Venus Williams", "ICT 10-E", "PE", 6, "Set realistic goals, keep re-evaluating, and be consistent.")
]



#presents classmates
def display_all():
    output = document.getElementById("output")
    output.innerHTML = ""

#guy seventeen will be below guy 16
    sorted_list = sorted(classmates, key=lambda cm: cm.class_number)

    for cm in sorted_list:
        output.innerHTML += cm.present()

# run once on load
display_all()

#so that you answer the questions
def add_classmate(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value
    number = int(document.getElementById("number").value)
    quote = document.getElementById("quote").value

#so we don't have a guy with no name go to our school
    if name == "" or section == "" or subject == "" or number == "" or quote == "":
        window.alert("You must have all fields filled")
        return
    
#so you won't have 2 guys who are class number 7
    for cm in classmates:
        if cm.class_number == number:
            window.alert("This class number is already taken. Please choose another.")
            return
    if number < 7 or number > 20:
        window.alert("The first 6 slots have been taken. Please choose a number between 7 and 20.")
        return
    new_cm = Classmate(name, section, subject, number, quote)
    classmates.append(new_cm)


    
#shows all
    display_all()
