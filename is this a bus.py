class stone:
    def __init__(self, name, max_speed, damage):
        self.name = name
        self.max_speed = max_speed
        self.damage = damage
class rok(stone):
    pass
boulder = rok("-.. .-- .- -.-- -. .", " vegeta: ITS OVER 9000!!!", 30000000000000)
print("roks name:", boulder.name, "roks speed after being yeeted:", boulder.max_speed, "the damage rok does on impact:", boulder.damage)