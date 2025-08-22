from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

categorias = ["Energia", "Pessoal", "Limpeza", "Materiais", "Insumos", "Serviços"]

@app.route('/')
def index():
    return render_template('index.html', categorias=categorias)

@app.route('/add', methods=['POST'])
def add_categoria():
    nova_categoria = request.form['categoria']
    if nova_categoria and nova_categoria not in categorias:
        categorias.append(nova_categoria)
    return redirect(url_for('index'))

@app.route('/delete/<categoria>')
def delete_categoria(categoria):
    if categoria in categorias:
        categorias.remove(categoria)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
