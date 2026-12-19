import random

LINES = [
    "The bus was late. Then the bus behind it was late. Then I was late.",
    "My alarm told me it was 9 AM. It lied. It was 7. I trusted the wrong clock.",
    "I stopped to help a turtle cross the road. The turtle won. I lost two hours.",
    "Traffic was so bad, the GPS started crying. I stayed with it.",
    "My coffee took 40 minutes to brew. Coffee is life. Life is late.",
    "The elevator decided to visit every floor. I visited none of them.",
    "I got dressed twice. The first outfit was wrong. The second was worse.",
    "My phone died on the way. The universe signaled: don't come.",
    "I took the scenic route. The scenery was not worth two hours.",
    "I was abducted by my own bed this morning. It held me hostage.",
]

if __name__ == "__main__":
    print(random.choice(LINES))
