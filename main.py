from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    name = document.querySelector("#name").value
    age = document.querySelector("#age").value
    pronouns = document.querySelector("#pronouns").value
    dream_school = document.querySelector("#dream_school").value
    dream_course = document.querySelector("#dream_course").value


    # Clear the output div first
    document.querySelector("#output").innerText = ""
    message = f"""👤 Student Profile
    Name   : {name}
    Age    : {age}
    Pronouns: {pronouns}
    Dream School  : {dream_school}
    Dream Course : {dream_course}

    ✏️ Notes:
    {name} is currently {age} years old. {pronouns} want/s to study in {dream_school} and take up {dream_course} as their course.
    This information was gathered through input fields and displayed using
    a multiline string in Python via PyScript.
    """

    display(message, target="output")



