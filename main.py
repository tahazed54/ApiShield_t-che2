import fastapi as fa
import pydantic as pyd
import sqlite3 as sq

#initialisation de la base
try:
    con=sq.connect("schema.bd")
    cur=con.cursor()
    #creation tableau d'users
    cur.execute('''create table users(
               owner_id int primary key,
               nom varchar(30))''')
    #creation tableau de notes
    cur.execute('''create table notes(
               id_note int primary key,
               titre varchar(30),
               contenue varchar(500),
               owner_id int,
               constraint owner_note
               foreign key (owner_id)
               references users(owner_id))''')
    con.commit()
    
    
except:#si les tableaux exist on va les vider
    cur.execute("drop table users")
    cur.execute("drop table notes")
    cur.execute('''create table users(
                owner_id int primary key,
                nom varchar(30))''')
    
    cur.execute('''create table notes(
               id_note int primary key,
               titre varchar(30),
               contenue varchar(500),
               owner_id int,
               constraint owner_note
               foreign key (owner_id)
               references users(owner_id))''')
    con.commit()

u=5
    
   

#ajouter deux utilisateur alice et bob de test et leurs notes initial
cur.execute("insert into users values (1,'Alice'),(2,'Bob')")
con.commit()
cur.execute("""insert into notes values
            (1,'salut1','salue, je suis Alice',1),
            (2,'test1','test par Alice',1),
            (3,'salut2','salue, je suis Bob',2),
            (4,'test2','test par Bob',2)""")
con.commit()
print(cur.execute("select * from notes").fetchall())
    
#creation les schéma pydantic
class NoteIn(pyd.BaseModel):
    owner_id:int
    titre:str =""
    contenue:str =""
class NoteOut(pyd.BaseModel):
    owner_id:int
    id_note:int




#creér un objet FastAPI et ses routes
app=fa.FastAPI()

#route d'obtenure un note 
@app.get("/notes")
def chercher(id_note:int,owner_id:int):
    con=sq.connect("schema.bd")
    cur=con.cursor()
    #verification si le note inexistant
    res=cur.execute("select * from notes where id_note="+str(id_note)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"note inexistant"}
    #verification si le utilisateur inexistant
    res=cur.execute("select * from users where owner_id="+str(owner_id)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"user inexistant"}
    #verification si le note est appartenant autre utilistaeur
    res=cur.execute('''select id_note,titre,contenue,owner_id
                    from notes 
                    where owner_id='''+str(owner_id)+'''
                    and id_note='''+str(id_note)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"note d'autrui"}
    #preparer les donner qu'il vas etre retourner a code 200
    res2=cur.execute('''select nom
                from users
                where owner_id='''+str(owner_id)).fetchone()
    con.close()
    return {
        "code":200,
        "detail": "lecture avec succer",
        "id_note":res[0],
        "titre":res[1],
        "contenue":res[2],
        "owner_id":res[3],
        "nom":res2[0]
        }

#route d'ajouter un note
@app.post("/creat_note")
def ajout(note_in: NoteIn):
    global u
    con=sq.connect("schema.bd")
    cur=con.cursor()
    #verification si le utilisateur inexistant
    res=cur.execute("select * from users where owner_id="+str(note_in.owner_id)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"user inexistant"}
    #ajouter un note
    cur.execute("insert into notes values("+str(u)+",'"+str(note_in.titre)+"','"+str(note_in.contenue)+"',"+str(note_in.owner_id)+")")
    con.commit()
    u=u+1
    print(cur.execute("select * from notes").fetchall())
    con.close()
    
    return {
        "code":201,
        "détail":"creation avec succer",
        "id_note":u,
        "owner_id":note_in.owner_id
        }

#route de modification un note
@app.put("/modifier_note")
def modifier(note_in: NoteIn , note_id:int):
    con=sq.connect("schema.bd")
    cur=con.cursor()
    #verification si le note inexistant
    res=cur.execute("select * from notes where id_note="+str(note_id)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"note inexistant"}
    #verification si le utilisateur inexistant
    res=cur.execute("select * from users where owner_id="+str(note_in.owner_id)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"user inexistant"}
    #verification si le note est appartenant autre utilistaeur
    res=cur.execute('''select id_note,titre,contenue,owner_id
                    from notes 
                    where owner_id='''+str(note_in.owner_id)+'''
                    and id_note='''+str(note_id)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"note d'autrui"}
    #modification de note
    cur.execute('''update notes
                set titre="'''+str(note_in.titre)+'''",contenue="'''+str(note_in.contenue)+'''"
                where id_note='''+str(note_id))
    con.commit()
    con.close()
    return {
        "code":200,
        "détail":"modification avec succer",
        "titre":note_in.titre,
        "contenue":note_in.contenue,
        "owner_id":note_in.owner_id
        }

#route de suppression un note
@app.delete("/delete_note")
def delete(note_out: NoteOut):
    con=sq.connect("schema.bd")
    cur=con.cursor()
    #verification si le note inexistant
    res=cur.execute("select * from notes where id_note="+str(note_out.id_note)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"note inexistant"}
    #verification si le utilisateur inexistant
    res=cur.execute("select * from users where owner_id="+str(note_out.owner_id)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"user inexistant"}
    #verification si le note est appartenant autre utilistaeur
    res=cur.execute('''select id_note,titre,contenue,owner_id
                    from notes 
                    where owner_id='''+str(note_out.owner_id)+'''
                    and id_note='''+str(note_out.id_note)).fetchone()
    if res==None:
        con.close()
        return {"code":404,"detail":"note d'autrui"}
    #suppression de note
    cur.execute("delete from notes where id_note="+str(note_out.id_note))
    con.commit()
    con.close()
    return {
        "code":204,
        "détail":"suppression avec succer",
        "id_note":note_out.id_note
        }
    
