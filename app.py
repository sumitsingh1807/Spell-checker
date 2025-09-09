from flask import Flask ,request ,render_template
from model import SpellCheckerModule

app = Flask(__name__)
spell_checker_module = SpellCheckerModule()

#routes
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/spell',methods=['POST','GET'])
def spell():
    if request.method=='POST':
        text=request.form['text']
        corrected_text= spell_checker_module.correct_spell(text)
        corrected_grammar= spell_checker_module.correct_grammar(text)
        corrected_grammar_text = spell_checker_module.correct_grammar_text(text)
        return render_template('index.html',corrected_text=corrected_text,corrected_grammar=corrected_grammar,corrected_grammar_text=corrected_grammar_text,original_text=text)
    return render_template('index.html')

@app.route('/grammar',methods=['POST','GET'])
def grammar():
    if request.method=='POST':
        text=request.form['file']
        corrected_text= spell_checker_module.correct_spell(text)
        corrected_grammar= spell_checker_module.correct_grammar(text)
        corrected_grammar_text = spell_checker_module.correct_grammar_text(text)
        return render_template('index.html',corrected_text=corrected_text,corrected_grammar=corrected_grammar,corrected_grammar_text=corrected_grammar_text,original_text=text)
    return render_template('index.html')








#python main
if __name__ == '__main__':
    app.run(debug=True)