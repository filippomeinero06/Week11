from database.dao import Dao

authors = Dao.read_all_authors()

sorted_authors = sorted(authors)
"""
for author in sorted_authors:
    print(author)
"""

rows = Dao.read_all_collaborations()
for row in rows:
    print(row)