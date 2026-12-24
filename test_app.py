from streamlit.testing.v1 import AppTest


def run_app():
    return AppTest.from_file("main.py").run()


def go(at, page):
    at.sidebar.radio[0].set_value(page).run()
    assert not at.exception, [e.value for e in at.exception]
    return at


def test_all_pages_load_without_colleges():
    at = run_app()
    for page in ["Create College", "Add Student", "Add Teacher",
                 "Display Students", "Display Teachers", "List College"]:
        go(at, page)


def test_full_flow():
    at = run_app()
    at.text_input[0].set_value("JNTU").run()
    at.button[0].click().run()
    assert at.success[0].value == "JNTU created successfully"

    go(at, "Add Student")
    at.text_input[0].set_value("101").run()
    at.text_input[1].set_value("Harsha").run()
    at.text_input[2].set_value("CSE").run()
    at.button[0].click().run()
    assert at.success[0].value == "Student added successfully"

    go(at, "Add Teacher")
    at.text_input[0].set_value("Maths").run()
    at.text_input[1].set_value("Rao").run()
    at.text_input[2].set_value("CSE").run()
    at.button[0].click().run()
    assert at.success[0].value == "teacher added successfully"

    texts = lambda a: [m.value for m in a.markdown]
    assert "1 : Harsha" in texts(go(at, "Display Students"))
    assert "1 : Rao" in texts(go(at, "Display Teachers"))
    assert "1 : JNTU" in texts(go(at, "List College"))


def test_empty_college_name_rejected():
    at = run_app()
    at.button[0].click().run()
    assert at.error[0].value == "Please enter a college name"
    assert not at.session_state.colleges
