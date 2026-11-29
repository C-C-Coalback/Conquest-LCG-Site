async def wyrdboy_stikk(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    primary_player.summon_token_at_planet("Snotlings", chosen_planet)
    self.delete_reaction()
