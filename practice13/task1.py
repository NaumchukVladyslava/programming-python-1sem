print("Naumchuk Vladyslava, IT-31")

import math

def main():

    print("\nВведіть розміри кімнати в метрах.")
    length = float(input("Довжина кімнати: "))
    width = float(input("Ширина кімнати: "))
    height = float(input("Висота кімнати: "))

    door_width = float(input("Ширина дверей: "))
    door_height = float(input("Висота дверей: "))
    window_width = float(input("Ширина вікна: "))
    window_height = float(input("Висота вікна: "))

    tile_side = float(input("Сторона квадратної плитки в сантиметрах: ")) / 100
    tile_price = float(input("Ціна однієї плитки у гривнях: "))

    if min(length, width, height, door_width, door_height,
           window_width, window_height, tile_side, tile_price) <= 0:
        print("Помилка: усі значення мають бути більшими за нуль")
        return

    floor_area = length * width
    wall_area = 2 * (length * height + width * height)
    wall_area -= door_width * door_height + window_width * window_height

    if wall_area <= 0:
        print("Помилка: перевірте розміри дверей і вікна")
        return

    floor_diagonal = math.hypot(length, width)
    room_diagonal = math.dist((0, 0, 0), (length, width, height))

    tile_area = tile_side ** 2
    tiles_exact = floor_area / tile_area
    tiles_round = round(tiles_exact)
    tiles_floor = math.floor(tiles_exact)
    tiles_ceil = math.ceil(tiles_exact)
    tiles_to_buy = math.ceil(tiles_exact * 1.10)

    paint_liters = wall_area / 10 * 2
    paint_cans = math.ceil(paint_liters / 2.5)

    cost_mul = tiles_to_buy * tile_price
    cost_sum = math.fsum([tile_price for _ in range(tiles_to_buy)])

    print(f"\nroom:          {length} x {width} x {height} m")
    print(f"floor area:    {floor_area:.2f} m2")
    print(f"wall area:     {wall_area:.2f} m2 (without door and window)")
    print(f"floor diag:    {floor_diagonal:.2f} m")
    print(f"room diag:     {room_diagonal:.2f} m")
    print(f"\ntiles exact:   {tiles_exact:.2f}")
    print(f"  round:       {tiles_round}")
    print(f"  floor:       {tiles_floor}")
    print(f"  ceil:        {tiles_ceil}")
    print(f"tiles to buy:  {tiles_to_buy} (+10% spare)")
    print(f"paint:         {paint_liters:.2f} l -> {paint_cans} cans of 2.5 l")
    print(f"\ntiles cost:    {cost_mul:.2f} UAH")
    print(f"sum == mul:    {cost_sum == cost_mul}")
    print(f"isclose:       {math.isclose(cost_sum, cost_mul)}")
    print(f"difference:    {abs(cost_sum - cost_mul)}")

if __name__ == "__main__":
    main()