from flask import Flask, render_template, request, redirect, url_for
from model import db,Player,Entry

from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kalibagi.db'

db.init_app(app)




with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template("home.html")
@app.route('/start')
def gamestarting():
    
    Player.query.delete()
    Entry.query.delete()
    db.session.commit()
        # return F"don't aloow to back heree"
    return render_template("startingpage.html")



@app.route('/gamestart', methods=['GET','POST'])
def gamestart():
    if request.method == 'POST':
        num_players = int(request.form['player_num'])
        for i in range(1, num_players + 1):
            pname = request.form[f'player_name_{i}']
            new_player = Player(name=pname)
            db.session.add(new_player)
        db.session.commit()
        return redirect(url_for('score'))
    

@app.route('/score')
def score():
    players = Player.query.all()
    Entr=Entry.query.all()
    # player_names = [player.name for player in players]
    entry_map = {}
    sum_map = {}
    for player in players:
        entry_map[player.id] = Entry.query.filter_by(player_id=player.id).all()
        # sum_prediction = sum(e.prediction for e in Entry if e.success)
        sum_map[player.id] = sum(e.prediction+e.extra_value*0.5 for e in entry_map[player.id] if e.success)
    return render_template('score.html', players=players,Entry=entry_map,Entr=Entr,sum=sum_map)

@app.route('/endgame',methods=['GET','POST'])
def endgame():
    return 'end game <a href="/">go to home</a>'








# next part is with perplixty 


@app.route('/add_entry', methods=['POST'])
def add_entry():
    players = Player.query.all()
    for player in players:
        prediction = int(request.form.get(f'prediction_{player.id}', 0))
        extra_value = float(request.form.get(f'extra_value_{player.id}', 0))
        success = f'success_{player.id}' in request.form
        # Create entry and save to DB
        entry = Entry(player_id=player.id, prediction=prediction, extra_value=extra_value, success=success)
        db.session.add(entry)
    db.session.commit()
    return redirect(url_for('score'))

# Render form page
@app.route('/input')
def input_page():
    players = Player.query.all()
    return render_template('input.html', players=players)


# perplixty en here



if __name__=="__main__":
    app.run(debug=True)

