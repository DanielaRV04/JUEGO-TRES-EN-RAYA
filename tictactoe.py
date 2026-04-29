# Importamos la libreria math para usar valores como infinito
import math

# Importamos copy para poder copiar el tablero sin modificar el original
import copy

# Definimos constantes para representar a los jugadores
X = "X"
O = "O"

# Representa una casilla vacia en el tablero
EMPTY = None


def initial_state():
    """
    Retorna el estado inicial del tablero (3x3 vacio).
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Determina que jugador tiene el turno actual.
    """
    # Contamos cuantas X hay en el tablero
    count_x = sum(row.count(X) for row in board)
    
    # Contamos cuantas O hay en el tablero
    count_o = sum(row.count(O) for row in board)
    
    # X siempre empieza.
    # Si hay mas X que O, entonces le toca a O.
    # Si estan iguales, le toca a X.
    return O if count_x > count_o else X


def actions(board):
    """
    Retorna un conjunto de todas las posiciones disponibles en el tablero.
    Cada accion es una tupla (fila, columna).
    """
    possible_actions = set()
    
    # Recorremos todo el tablero
    for i in range(3):
        for j in range(3):
            
            # Si la casilla esta vacia, es una jugada valida
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    
    return possible_actions


def result(board, action):
    """
    Retorna un nuevo tablero despues de aplicar una accion.
    """
    i, j = action  # Obtenemos fila y columna
    
    # Verificamos que la casilla este libre
    if board[i][j] is not EMPTY:
        raise Exception("Accion no valida: la celda ya esta ocupada.")
    
    # Creamos una copia del tablero para no modificar el original
    new_board = copy.deepcopy(board)
    
    # Colocamos la jugada del jugador actual en la posicion indicada
    new_board[i][j] = player(board)
    
    return new_board


def winner(board):
    """
    Determina si hay un ganador en el tablero.
    Retorna 'X', 'O' o None.
    """
    
    # Revisamos filas y columnas
    for i in range(3):
        
        # Verifica si toda una fila tiene el mismo simbolo
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]
        
        # Verifica si toda una columna tiene el mismo simbolo
        if board[0][i] == board[1][i] == board[2][i] != EMPTY:
            return board[0][i]
            
    # Revisamos diagonal principal
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    
    # Revisamos diagonal secundaria
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]
        
    # Si no hay ganador
    return None


def terminal(board):
    """
    Retorna True si el juego termino, False en caso contrario.
    """
    
    # Si hay un ganador, el juego termino
    if winner(board) is not None:
        return True
    
    # Revisamos si quedan espacios vacios
    for row in board:
        if EMPTY in row:
            return False  # Aun se puede jugar
    
    # Si no hay espacios vacios, es empate
    return True


def utility(board):
    """
    Asigna un valor al tablero:
    1  -> gana X
    -1 -> gana O
    0  -> empate
    """
    win = winner(board)
    
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Implementa el algoritmo Minimax para encontrar la mejor jugada.
    """
    
    # Si el juego ya termino, no hay movimientos posibles
    if terminal(board):
        return None

    # Determinamos quien juega ahora
    current_player = player(board)
    
    # Si juega X (maximizador)
    if current_player == X:
        v = -math.inf  # Inicializamos con el peor valor posible
        best_move = None
        
        # Probamos todas las jugadas posibles
        for action in actions(board):
            
            # Evaluamos el resultado de la jugada
            move_val = min_value(result(board, action))
            
            # Elegimos la jugada que maximiza el valor
            if move_val > v:
                v = move_val
                best_move = action
        
        return best_move
    
    else:
        # Si juega O (minimizador)
        v = math.inf
        best_move = None
        
        for action in actions(board):
            
            # Evaluamos el resultado
            move_val = max_value(result(board, action))
            
            # Elegimos la jugada que minimiza el valor
            if move_val < v:
                v = move_val
                best_move = action
        
        return best_move


def max_value(board):
    """
    Calcula el valor maximo posible (turno de X).
    """
    
    # Si el juego termino, devolvemos el valor del tablero
    if terminal(board):
        return utility(board)
    
    v = -math.inf
    
    # Evaluamos todas las jugadas posibles
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    
    return v


def min_value(board):
    """
    Calcula el valor minimo posible (turno de O).
    """
    
    if terminal(board):
        return utility(board)
    
    v = math.inf
    
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    
    return v