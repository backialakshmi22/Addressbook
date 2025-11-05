# flask module
from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add")
def add():
    return render_template("add.html")

@app.route("/savedetails", methods=["POST", "GET"])
def saveDetails():
    msg = ""
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]
            address = request.form["address"]

            with sqlite3.connect("addressbook.db") as con:
                cur = con.cursor()
                # ✅ fixed SQL syntax here
                cur.execute("INSERT INTO Address (name, email, address) VALUES (?, ?, ?)", 
                            (name, email, address))
                con.commit()
                msg = "Contact successfully added"
        except:
            con.rollback()
            msg = "We could not add the contact to the list"
        finally:
            con.close()
            return render_template("success.html", msg=msg)

@app.route("/view")
def view():
    con = sqlite3.connect("addressbook.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM Address")
    rows = cur.fetchall()
    con.close()
    return render_template("view.html", rows=rows)

@app.route("/delete")
def delete():
    return render_template("delete.html")

@app.route("/deleterecord", methods=["POST"])
def deleterecord():
    id = request.form.get("id")  # ✅ safer version
    msg = ""
    if id:
        with sqlite3.connect("addressbook.db") as con:
            try:
                cur = con.cursor()
                cur.execute("DELETE FROM Address WHERE id = ?", (id,))
                con.commit()
                msg = "Contact successfully deleted"
            except:
                msg = "Record could not be deleted"
            finally:
                con.close()
    else:
        msg = "No ID received from form"
    return render_template("delete_record.html", msg=msg)


# ✅ Corrected line below
if __name__ == "__main__":
    app.run(debug=True)
