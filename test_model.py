from database.dao import Dao
from model.model import Model

model = Model()
model.createGraph()
print(model._grafo)

#collaborations = Dao.read_all_collaborations(model._dizionario_autori)
"""for collaboration in collaborations:
    print(collaboration)"""

#model.get_authorships()

model.createGraphWithSimpleSQL()
print(model._grafo)
