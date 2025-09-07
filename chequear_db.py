import sqlite3
con = sqlite3.connect('chat.db')
cur = con.cursor()
for row in cur.execute('SELECT id, contenido, fecha_envio, ip_cliente FROM mensajes ORDER BY id DESC LIMIT 10'):
    print(row)
con.close()
