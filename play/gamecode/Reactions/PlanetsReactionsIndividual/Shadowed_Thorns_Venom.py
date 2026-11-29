async def shadowed_thorns_venom(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if self.get_red_icon(chosen_planet):
            og_pla, og_pos = reaction.misc_target_unit
            if og_pla != chosen_planet:
                primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
                reaction.chosen_first_card = False
                reaction.misc_target_unit = (-1, -1)
