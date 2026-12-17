async def swordwind_wave_serpent(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if abs(planet_pos - chosen_planet) == 1:
        primary_player.reset_aiming_reticle_in_play(planet_pos, unit_pos)
        primary_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet, card_effect=True)
        self.delete_reaction()
