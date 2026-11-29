async def foresight(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    warlord_planet = primary_player.warlord_commit_location
    new_planet = int(game_update_string[1])
    if warlord_planet != new_planet:
        primary_player.commit_warlord_to_planet_from_planet(warlord_planet, new_planet)
        self.delete_reaction()
