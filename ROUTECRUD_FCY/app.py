from flask import Flask, request, jsonify
app = Flask(__name__)

tareas =[
    {'id':1, 'tareas':'Aprender Flask', 'completada':False},
    {'id':2, 'tareas':'Practicar Flask', 'completada':False}
]

#GET - Obtener todas las tareas 


@app.route("/api/tareas", methods=['GET'])
def lista_tareas():
    return jsonify(tareas)

#GET -Obtener una tarea especifica


@app.route("/api/tareas/<int:tarea_id>", methods=['GET'])
def obtener_tarea(tarea_id):
    tarea=None
    for t in tareas:
        if t ['id'] ==tarea_id:
            tarea=t
            break
    if tarea:
        return jsonify(tarea)
    return jsonify({'error':'tarea no encontrada'}), 404


#POST -crear una nueva tarea 


@app.route("/api/tareas", methods=['POST'])
def crear_tarea():
    nueva_tarea={
        'id':len(tareas)+1, 
        'tarea':request.json.get('tarea', ''),
        'completada':request.json.get('completada',False)
        
    }
    tareas.append(nueva_tarea)
    return jsonify(nueva_tarea), 201


#DELETE _ eliminar tareas 


@app.route("/api/tareas/<int:tarea_id>", methods=['DELETE'])
def eliminar_tarea(tarea_id):
    global tareas
    tareas =[ t for t in tareas if t['id']!= tarea_id]
    return jsonify({'mensaje': 'tarea eliminada'}), 200

if __name__=="__main__":
    app.run(debug=True)