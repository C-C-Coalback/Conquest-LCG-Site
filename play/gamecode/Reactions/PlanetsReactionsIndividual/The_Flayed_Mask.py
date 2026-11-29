async def the_flayed_mask(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if chosen_planet != 0:
        await self.send_update_message("Planet chosen for The Flayed Mask.")
        primary_player.the_flayed_mask_planet = chosen_planet
        self.delete_reaction()
