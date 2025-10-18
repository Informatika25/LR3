import time
import pygame
import logging
logging.basicConfig(level=logging.INFO, filename="py_log.log",filemode="w", format="%(asctime)s %(levelname)s %(message)s")

# --- Настройки ---
# Эти настройки нужно будет добавить в ваш код
screen_width = 800
screen_height = 600
bar_width = 5
delay = 0 # Задержка между кадрами

# --- Инициализация Pygame (или другой библиотеки) ---
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
font = pygame.font.Font(None, 30)

def draw_bars(data, color):
    """Отрисовывает столбцы на экране."""
    screen.fill((0, 0, 0)) # Очистка экрана
    bar_height = [h * screen_height / max(data) for h in data]
    for i, height in enumerate(bar_height):
        pygame.draw.rect(screen, color, (i * bar_width, screen_height - height, bar_width, height))
        pygame.display.flip()
        time.sleep(delay)
    pass # Замените на реальную отрисовку

# --- Алгоритм ---
def visualize_bubble_sort(data):
    logging.info(f"Start bubble sort")
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            # Сравниваем элементы
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]

                # Визуализация шага
                draw_bars(data, (255, 0, 0)) # Красный цвет для меняющихся
            else:
                # Визуализация шага
                draw_bars(data, (0, 0, 255)) # Синий цвет для несравнивающихся
        # Визуализация шага
        draw_bars(data, (0, 255, 0)) # Зеленый цвет для уже отсортированной части
    logging.info(f"End bubble sort")


def insertion_sort(nums):
    logging.info(f"Start insertion sort")
    for i in range(1, len(nums)):
        item_to_insert = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > item_to_insert:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = item_to_insert
        # Визуализация шага
        draw_bars(nums, (255, 0, 0))  # Красный цвет для меняющихся
        # Визуализация шага
    draw_bars(nums, (0, 255, 0))  # Зеленый цвет для уже отсортированной части
    logging.info(f"End insertion sort")

def selection_sort(nums):
    logging.info(f"Start selection sort")
    k = 0
    for i in range(len(nums)):
        lowest_value_index = i
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[lowest_value_index]:
                lowest_value_index = j
        nums[i], nums[lowest_value_index] = nums[lowest_value_index], nums[i]
        # Визуализация шага
        draw_bars(nums, (255, 0, 0))  # Красный цвет для меняющихся
        # Визуализация шага
    draw_bars(nums, (0, 255, 0))  # Зеленый цвет для уже отсортированной части
    logging.info(f"End selection sort")

def merge(left_list, right_list):
    logging.info(f"Start merge sort")
    sorted_list = []
    left_list_index = right_list_index = 0


    left_list_length, right_list_length = len(left_list), len(right_list)

    for _ in range(left_list_length + right_list_length):
        if left_list_index < left_list_length and right_list_index < right_list_length:
            if left_list[left_list_index] <= right_list[right_list_index]:
                sorted_list.append(left_list[left_list_index])
                left_list_index += 1
            else:
                sorted_list.append(right_list[right_list_index])
                right_list_index += 1

        elif left_list_index == left_list_length:
            sorted_list.append(right_list[right_list_index])
            right_list_index += 1
        elif right_list_index == right_list_length:
            sorted_list.append(left_list[left_list_index])
            left_list_index += 1
        # Визуализация шага
        draw_bars(sorted_list, (255, 0, 0))  # Красный цвет для меняющихся
        # Визуализация шага
        draw_bars(sorted_list, (0, 255, 0))  # Зеленый цвет для уже отсортированной части
    logging.info(f"End merge sort")

    return sorted_list


def merge_sort(nums):
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2

    left_list = merge_sort(nums[:mid])
    right_list = merge_sort(nums[mid:])

    return merge(left_list, right_list)
# --- Основной блок ---
if __name__ == '__main__':
    import random
    my_list = [random.randint(1, 100) for _ in range(100)]

    selection_sort(my_list)
    my_list = [random.randint(1, 100) for _ in range(100)]
    visualize_bubble_sort(my_list)
    my_list = [random.randint(1, 100) for _ in range(100)]
    insertion_sort(my_list)
    my_list = [random.randint(1, 100) for _ in range(100)]
    merge_sort(my_list)
    print("Отсортированный список:", my_list)


    pass
