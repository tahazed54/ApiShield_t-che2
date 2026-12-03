# schema.db (le base de donnée)
creation de base et des tableaux et les donnée initiale se faire de façon automatique chaque fois le programme est executer
## tables
### notes
	(id_note int primary key,
    titre varchar(30),
    contenue varchar(500),
    owner_id int,
    constraint owner_note
    foreign key (owner_id)
    references users(owner_id))
    
### users
	(owner_id int primary key,
    nom varchar(30))
    
### initial_inserts
	[(1, 'salut1', 'salue, je suis Alice', 1), 
	(2, 'test1', 'test par Alice', 1), 
	(3, 'salut2', 'salue, je suis Bob', 2), 
	(4, 'test2', 'test par Bob', 2)]
	
# API
dans le terminal dans votre venv enter:

uvicorn main:app -\-reload

## GET_Requete
### chemin
/notes
### Query_parametre
id_note: entier
owner_id
### RESULTS
1.note inexistant:

{"code":404,"detail":"note inexistant"}

2.utilisateur inexistant:

{"code":404,"detail":"user inexistant"}

3.accés au note d'autrui:

{"code":404,"detail":"note d'autrui"}

4.succée:

{

	"code":200, 
	"detail":"lecture avec succer",
	"id_note":entier, 
	"titre":chaine,
	"contenue":chaine,
	"owner_id":entier,"nom":chaine 

}

## POST_Requete
### chemin
/creat_note
### Body_Requete
NoteIn:

	{
		owner_id:int
    	titre:str =""
    	contenue:str =""
	}
	
### RESULTS
1.utilisateur inexistant:

{"code":404,"detail":"user inexistant"}

2.succée:

{

	"code":201,
	"détail":"creation avec succer",
	"id_note":entier,
	"owner_id":NoteIn.owner_id
	
}

## PUT_Requete
### chemin
/modifier_note
### Query_parametre
id_note: entier
### Body_Requete
NoteIn:

	{
	
		owner_id:int
    	titre:str =""
    	contenue:str =""
    	
	}
	
### RESULTS
1.note inexistant:

{"code":404,"detail":"note inexistant"}

2.utilisateur inexistant:

{"code":404,"detail":"user inexistant"}

3.accés au note d'autrui:

{"code":404,"detail":"note d'autrui"}

4.succée:

{

	"code":200,
	"détail":"modification avec succer",
	"titre":NoteIn.titre,
	"contenue":NoteIn.contenue,
	"id_note":note_id
}

## DELETE_Requete
### chemin
/delete_note
### Body_Requete
NoteOut:

	{
	
    	owner_id:int
    	id_note:int
    	
    }
    
### RESULTS
1.note inexistant:

{"code":404,"detail":"note inexistant"}

2.utilisateur inexistant:

{"code":404,"detail":"user inexistant"}

3.accés au note d'autrui:

{"code":404,"detail":"note d'autrui"}

4.succée:

{

	"code":204,
    "détail":"suppression avec succer",
    "id_note":NoteOut.id_note
    
}
