async def tunneling_mawloc(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    card_type = primary_player.get_card_type_given_pos(planet_pos, unit_pos)
    if card_type == "Army":
        if not reaction.chosen_first_card:
            primary_player.move_unit_to_planet(planet_pos, unit_pos, reaction.misc_target_planet)
            self.infest_planet(reaction.misc_target_planet, primary_player)
            self.delete_reaction()
    elif card_type == "Token":
        primary_player.move_unit_to_planet(planet_pos, unit_pos, reaction.misc_target_planet)
        reaction.misc_counter += 1
        reaction.chosen_first_card = True
        if reaction.misc_counter > 3:
            self.infest_planet(reaction.misc_target_planet, primary_player)
            self.delete_reaction()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Invalid target for " + current_reaction + ".")
