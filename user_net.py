import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

class UserGraph:
    def __init__(self, user_id, name, connections):
        self.user_id = user_id
        self.name = name
        self.connections = connections
    
    def show_info(self):
        print(f"User ID: {self.user_id}")
        print(f"Name: {self.name}")
        for connection in self.connections:
            print(f"Connection: {connection}")
    @staticmethod
    def crete_user_table():
        conn = sqlite3.connect('user_graph.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                name TEXT,  
                degree integer    
            )
        ''')
        conn.commit()
        conn.close()
    @staticmethod
    def save_to_db( list):
        conn = sqlite3.connect('user_graph.db')
        cursor = conn.cursor()
    
        for user in list:
            cursor.execute('''
                INSERT INTO users (user_id, name, degree) VALUES (?, ?, ?)
            ''', (user.user_id, user.name, user.calculate_degree()))
        conn.commit()
        conn.close()

    def calculate_degree(self):
        return sum(self.connections)
    
    @staticmethod
    def top10_chatbar(user_graphs):
        user_graphs.sort(key=lambda x:x.calculate_degree(), reverse=True)
        top10=user_graphs[:10]
        names=[user.name for user in top10]
        degrees=[user.calculate_degree() for user in top10]
        plt.bar(names, degrees)
        plt.xlabel('User Name')
        plt.ylabel('Degree')
        plt.title('Top 10 Users by Degree')
        plt.show()
    @staticmethod
    def is_graph_simetric(matrix):
        n=len(matrix)
        for i in range(n):
            for j in range(n):
                if matrix[i][j] != matrix[j][i]:
                    return False
        return True
    
    @staticmethod
    def only_matrix(user_graphs):
        matrix = []
        for user in user_graphs:
            matrix.append(user.connections)
        return matrix
    
if __name__ == "__main__":
    
    df= pd.read_excel("network_data.xlsx")
    

    UserGraph_list = []
    for index, row in df.iterrows():
        user_id = row['user_id']
        name = row['name']
        connections = [row[f'u{i}'] for i in range(1,len(row)-1)] # Assuming connections are stored as comma-separated values
        user_graph = UserGraph(user_id, name, connections)
        UserGraph_list.append(user_graph)

    print(df)
    conn=sqlite3.connect('user_graph.db')
    cursor = conn.cursor()
    cursor.execute('DROP TABLE IF EXISTS users')
    conn.commit()
    conn.close()
    UserGraph_list[0].show_info()
    UserGraph.crete_user_table()
    UserGraph.save_to_db(UserGraph_list)

    UserGraph.top10_chatbar(UserGraph_list)
    m=UserGraph.only_matrix(UserGraph_list)
    print(m)

    print(UserGraph.is_graph_simetric(m))