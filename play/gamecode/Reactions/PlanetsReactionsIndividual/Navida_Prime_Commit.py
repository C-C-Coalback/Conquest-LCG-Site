async def navida_prime_commit(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if abs(chosen_planet - planet_pos) == 1:
        self.create_reaction(self.planet_array[chosen_planet] + " Commit", primary_player.name_player,
                             (int(primary_player.number), planet_pos, -1))
        self.delete_reaction()
