import heapq
import time
import gym_super_mario_bros
from nes_py.wrappers import JoypadSpace
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT


# 1) Algoritmo A*
def a_star_search(start, goal, grid):
    """Devuelve la lista de posiciones desde start hasta goal usando A*."""
    rows, cols = len(grid), len(grid[0])
    open_set = [(0, start)]
    came_from = {}
    g_score = {start: 0}

    def h(pos):
        # Heurística: distancia ManhattanS
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if (
                0 <= neighbor[0] < rows
                and 0 <= neighbor[1] < cols
                and grid[neighbor[0]][neighbor[1]] == 0
            ):
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f = tentative_g + h(neighbor)
                    heapq.heappush(open_set, (f, neighbor))
    return None


# 2) Simulación de un mapa del nivel
def generar_mapa_demo():
    """
    Crea un mapa simplificado (matriz 0 y 1).
    0 = libre, 1 = obstáculo
    """
    grid = [
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        [0, 1, 1, 0, 0, 1, 0, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
        [0, 1, 0, 1, 1, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    ]
    return grid


# 3) Ejecutar el entorno y seguir el camino
def run_a_star_agent():
    env = gym_super_mario_bros.make("SuperMarioBros-1-1-v0", apply_api_compatibility=True, render_mode="human")
    env = JoypadSpace(env, SIMPLE_MOVEMENT)
    state = env.reset()

    # Mapa simplificado
    grid = generar_mapa_demo()
    start = (0, 0)
    goal = (4, 9)

    path = a_star_search(start, goal, grid)
    print("Ruta encontrada:", path)

    if not path:
        print("No se encontró camino")
        env.close()
        return

    # Simulación del movimiento según el camino
    for step in path:
        # Acción simple: avanzar a la derecha (índice 1 en SIMPLE_MOVEMENT)
        action = 1
        state, reward, terminated, truncated, info = env.step(action)
        env.render()
        time.sleep(0.1)
        if terminated or truncated:
            break

    env.close()


#if __name__ == "__main__":
 #   run_a_star_agent()

if __name__ == "__main__":
    grid = generar_mapa_demo()
    start = (0, 0)
    goal = (4, 9)
    path = a_star_search(start, goal, grid)
    for row in grid:
        print(row)
    print("\nRuta encontrada:", path)