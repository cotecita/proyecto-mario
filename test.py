import gym
import gym_super_mario_bros
from nes_py.wrappers import JoypadSpace
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT
import time

# Crear entorno clásico (Gym)
env = gym_super_mario_bros.make(
    "SuperMarioBros-1-1-v0",  # usa v0, es el más estable
    apply_api_compatibility=True,
    render_mode="human"
)
env = JoypadSpace(env, SIMPLE_MOVEMENT)

state = env.reset()
done = False

for step in range(2000):
    action = env.action_space.sample()
    state, reward, terminated, truncated, info = env.step(action)
    done = terminated or truncated

    if done:
        state = env.reset()
    time.sleep(1/60)  # limitar FPS a ~60

env.close()