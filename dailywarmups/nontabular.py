import pandas as pd
games = {
    "Zelda": {"genre": "Adventure", "sales": {"copies": 32000000}},
    "Tetris": {"genre": "Puzzle"},
    "Halo": {"sales": {"copies": 81000000}}
}
"""
total=[]
for game, info in games.items():
    total.append({'games': game,
                  'genre': info.get('genre', 'unknown'),
                  'copies': info.get('sales', {}).get('copies', 0)})
table=pd.DataFrame(total)
print(table)
"""
import pandas as pd

rows = []
for name, info in games.items():
    genre = info.get("genre", "Unknown")
    copies = info.get("sales", {}).get("copies", 0)
    rows.append([name, genre, copies])

table = pd.DataFrame(rows)
table.columns = ["game", "genre", "copies"]
table.loc[table['copies']>50000000, ['game', 'copies']]
print(table)