# # project/models.py
# # Coltrane Margosian. coltrane@bu.edu. 2026-11-26
# # This file defines each model used in Tradewinds.

# from django.db import models

# # Create your models here.

# class Game(models.Model):
#     """Define a Game class which tracks the general informaton regarding one
#     game session."""
#     game_id = models.CharField(max_length=8)
#     timestamp = models.DateTimeField(auto_now_add=True)
#     month = models.IntegerField()
#     year = models.IntegerField()
#     current_city = models.IntegerField()
#     bounty_dest1 = models.IntegerField()
#     bounty_dest2 = models.IntegerField()
#     bounty_name = models.TextField(blank=True)

#     def __str__(self):
#         """Return a string displaying a Game session's summary."""
#         return f'Game {self.game_id} at {self.timestamp}'

# class Player(models.Model):
#     """Define a Player class which tracks the information regarding one
#     Player."""
#     game = models.OneToOneField(Game, on_delete=models.CASCADE)
#     character = models.CharField(max_length=15)
#     cash = models.PositiveBigIntegerField()
#     bank = models.PositiveBigIntegerField()
#     debt = models.PositiveBigIntegerField()
#     gm = models.IntegerField()
#     arms = models.IntegerField()
#     st = models.IntegerField()
#     dd = models.IntegerField()
#     gossamer_level = models.IntegerField()
#     bounties_owed = models.IntegerField()

#     def __str__(self):
#         """Return a string displaying a Player's summary."""
#         return f'{self.character}. Cash: {self.cash} Bank: {self.bank} Debt: {self.debt} Game: {self.game}'

# class City(models.Model):
#     """Define a City class which tracks the information regarding one
#     of five ports per game."""
#     game = models.ForeignKey(Game, on_delete=models.CASCADE)
#     city = models.CharField(max_length=10)
#     gm = models.IntegerField()
#     arms = models.IntegerField()
#     st = models.IntegerField()
#     dd = models.IntegerField()
#     warehouse_owned = models.BooleanField()
#     warehouse_price = models.IntegerField()
#     cheap_month = models.IntegerField()
#     cheap_good = models.IntegerField()
#     expensive_month = models.IntegerField()
#     expensive_good = models.IntegerField()

#     def __str__(self):
#         """Return a string displaying a City's summary."""
#         return f'{self.city} of {self.game}'

# class Ship(models.Model):
#     """Define a Ship class which tracks the information regarding one ship,
#     owned either by the player or by enemy pirates."""
#     game = models.ForeignKey(Game, on_delete=models.CASCADE)
#     enemy = models.BooleanField()
#     ship_type = models.CharField()
#     max_hp = models.IntegerField()
#     hp = models.IntegerField()
#     max_cargo = models.IntegerField()
#     cannons = models.IntegerField()
#     sunken = models.BooleanField()
#     targeted = models.BooleanField()

#     def __str__(self):
#         """Return a string displaying a Ships's summary."""
#         return f'{self.ship_type} with {self.cannons} cannons of {self.game}'

# class Warehouse(models.Model):
#     """Define a Warehouse class which tracks the inventory of each City's
#     warehouse."""
#     game = models.ForeignKey(Game, on_delete=models.CASCADE)
#     city = models.IntegerField()
#     gm = models.IntegerField()
#     arms = models.IntegerField()
#     st = models.IntegerField()
#     dd = models.IntegerField()
#     guards_contract = models.IntegerField()
#     guards_price = models.IntegerField()

#     def __str__(self):
#         """Return a string displaying a Ships's summary."""
#         return f'Warehouse in city {self.city} of {self.game}'

# class Ranking(models.Model):
#     """Define a Ranking class describing one position on the leaderboard."""
#     player = models.TextField(blank=True)
#     score = models.IntegerField()
#     months = models.IntegerField()
#     timestamp = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         """Return a string displaying a Score's summary."""
#         return f'{self.player} at {self.timestamp}'
