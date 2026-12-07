import mysql.connector

def getcon():
    '''
    MYSQL CONNECTIVITY FUNCTION....
    '''
    conn=mysql.connector.connect(
        user='Tandrima',
        password='Tandrima@123',
        host='localhost',
        database='studentdata',
        port=3306
        )
    if conn.is_connected():
        print('DB CONNECTION DONE-----')
    return conn
print('connected...')


