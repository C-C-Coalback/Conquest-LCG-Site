async def wildrider_vyper(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if chosen_planet != planet_pos:
        valid_planet = False
        for i in range(primary_player.count_units_at_planet(chosen_planet)):
            if primary_player.get_card_given_pos(chosen_planet, i).valid_target_ashen_banner:
                valid_planet = True
        for i in range(secondary_player.count_units_at_planet(chosen_planet)):
            if secondary_player.get_card_given_pos(chosen_planet, i).valid_target_ashen_banner:
                valid_planet = True
        if valid_planet:
            primary_player.reset_aiming_reticle_in_play(planet_pos, unit_pos)
            primary_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet)
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                current_reaction + " cannot move to that planet.")
